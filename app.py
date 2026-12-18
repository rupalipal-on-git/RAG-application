from flask import Flask, render_template, request
import os
from rag_pipeline import process_pdf

app = Flask(__name__)

# Create uploads folder automatically
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

qa_chain = None


@app.route("/", methods=["GET", "POST"])
def index():
    global qa_chain

    message = None
    answer = None

    if request.method == "POST":

        # 📂 File Upload Handling
        if "file" in request.files:
            file = request.files["file"]

            if file and file.filename != "":
                file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
                file.save(file_path)

                # Process PDF
                qa_chain = process_pdf(file_path)

                if qa_chain is None:
                    message = "❌ Invalid or corrupted PDF. Please upload a valid file."
                else:
                    message = "✅ PDF processed successfully! You can now ask questions."

        # 💬 Question Handling
        elif "question" in request.form:
            question = request.form["question"]

            if qa_chain:
                try:
                    answer = qa_chain.run(question)
                except Exception as e:
                    answer = f"Error generating answer: {str(e)}"
            else:
                message = "⚠️ Please upload and process a PDF first."

    return render_template("index.html", message=message, answer=answer)


if __name__ == "__main__":
    app.run(debug=True)