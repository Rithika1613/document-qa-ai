from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from transformers import pipeline
from pypdf import PdfReader
from flask import Flask, render_template, request, jsonify
import os
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

generator = pipeline(
    "text-generation",
    model="google/flan-t5-small"
)

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text
    return text


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_text(text)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    if "document" not in request.files:
        return jsonify({
            "message": "No file selected"
        })

    file = request.files["document"]

    if file.filename == "":
        return jsonify({
            "message": "Please select a file"
        })

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    text = extract_text(filepath)
    chunks = split_text(text)

    db = FAISS.from_texts(
        chunks,
        embeddings
    )

    db.save_local("faiss_index")

    print("\n===== PDF CONTENT =====\n")
    print(text[:1000])

    print(f"\nNumber of chunks: {len(chunks)}")

    return jsonify({
        "message": f"{file.filename} uploaded and processed successfully"
    })


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data["question"]

    db = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = db.similarity_search(
        question,
        k=3
    )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f'''
Context:
{context}

Question:
{question}

Answer based only on the context.
'''

    result = generator(
        prompt,
        max_length=200,
        do_sample=False
    )

    answer = result[0]["generated_text"]

    return jsonify({
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)
