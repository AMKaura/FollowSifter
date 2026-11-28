from pyscript import document, when
import asyncio


# Allow files to be dropped
@when("dragover", "#drop-zone")
def drag_over(event):
    event.preventDefault()


# Handle dropped files
@when("drop", "#drop-zone")
def drop(event):
    event.preventDefault()

    files = event.dataTransfer.files

    if files.length > 0:
        file = files.item(0)

        asyncio.ensure_future(
            read_file(file.name, file.text())
        )


# Read the contents of the file
async def read_file(filename, content):

    file_content = await content

    document.getElementById("status").textContent = (
        f"File received: {filename}"
    )

    print(filename)
    print(file_content)