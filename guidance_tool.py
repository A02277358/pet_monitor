import requests
from bs4 import BeautifulSoup


SOURCE_URL = (
    "https://www.aspca.org/pet-care/dog-care/"
    "common-dog-behavior-issues/separation-anxiety"
)


def retrieve_guidance(keyword):
    response = requests.get(SOURCE_URL, timeout=10)
    response.raise_for_status()

    page = BeautifulSoup(response.text, "html.parser")
    for paragraph in page.find_all("p"):
        text = paragraph.get_text(" ", strip=True)
        if keyword.casefold() in text.casefold() and len(text) >= 80:
            return {"source_url": SOURCE_URL, "passage": text[:800]}

    raise ValueError(f"No ASPCA passage matched {keyword!r}.")


if __name__ == "__main__":
    result = retrieve_guidance("pacing")
    print(result["source_url"])
    print(result["passage"])