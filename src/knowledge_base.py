from pathlib import Path


KB = Path(
    "knowledge_base"
)


KB.mkdir(
    exist_ok=True
)


def add_pdf(uploaded_file):

    try:

        import PyPDF2

        reader = PyPDF2.PdfReader(
            uploaded_file
        )

        count = 0

        for page in reader.pages:

            text = page.extract_text()

            if text:

                path = KB / (
                    f"document_{count}.txt"
                )

                path.write_text(
                    text,
                    encoding="utf-8"
                )

                count += 1

        return count

    except Exception:

        return 0


def search_knowledge(query):

    results = []

    words = set(
        query.lower().split()
    )


    for file in KB.glob(
        "*.txt"
    ):

        text = file.read_text(
            encoding="utf-8"
        )

        score = sum(
            word in text.lower()
            for word in words
        )

        if score > 0:

            results.append(
                text[:500].replace(
                    "\n",
                    " "
                )
            )


    return results[:3]