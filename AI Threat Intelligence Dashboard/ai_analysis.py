from openai import OpenAI
from database import SessionLocal, Article

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


def analyze_articles():
    db = SessionLocal()

    articles = db.query(Article).all()

    for article in articles:
        if article.category != "Uncategorized":
            continue

        prompt = f'''
        Analyze this cybersecurity article.

        Title:
        {article.title}

        Summary:
        {article.summary}

        Return:
        1. Short summary
        2. Threat category
        '''

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        result = response.choices[0].message.content

        article.summary = result

        lower = result.lower()

        if "ransomware" in lower:
            article.category = "Ransomware"
        elif "phishing" in lower:
            article.category = "Phishing"
        elif "malware" in lower:
            article.category = "Malware"
        else:
            article.category = "General"

    db.commit()
    db.close()


if __name__ == "__main__":
    analyze_articles()