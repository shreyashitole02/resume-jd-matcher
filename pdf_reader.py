# We are importing the PyPDF2 library so we can use it in our code.
# "import" means: go find this library and bring it in so I can use it.
import PyPDF2

# We are defining a function called "extract_text_from_pdf"
# A function is a reusable block of code.
# "pdf_path" is the input — it's the location of the PDF file on your computer.
def extract_text_from_pdf(pdf_path):

    # "open()" opens a file on your computer.
    # "rb" means "read binary" — PDFs are binary files, not plain text files.
    # "as pdf_file" gives the opened file a nickname: pdf_file
    with open(pdf_path, "rb") as pdf_file:

        # PdfReader is a tool inside PyPDF2 that can read a PDF.
        # We pass our open file into it.
        # "reader" now holds everything about our PDF.
        reader = PyPDF2.PdfReader(pdf_file)

        # An empty string where we'll collect text from all pages.
        all_text = ""

        # "reader.pages" gives us a list of all pages.
        # This loop goes through each page one at a time.
        for page in reader.pages:

            # extract_text() reads the text off one page.
            page_text = page.extract_text()

            # Sometimes a page is empty — extract_text() returns None then.
            # This check makes sure we only add real text.
            if page_text:

                # Add this page's text to all_text, with a newline after it.
                all_text += page_text + "\n"

    # Send the collected text back to whoever called this function.
    return all_text


# This is the part that actually RUNS when you execute this file.
# We call our function and pass in the filename of our resume.
resume_text = extract_text_from_pdf("resume.pdf")

# Print a label so we know what we're looking at.
print("========== RESUME TEXT ==========")

# Print the actual extracted text.
print(resume_text)

# Print a closing label.
print("========== END OF RESUME ==========")