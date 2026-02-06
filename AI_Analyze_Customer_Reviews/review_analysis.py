from textblob import TextBlob

def analyze_reviews(file_name):
    positive = 0
    negative = 0
    neutral = 0

    print("Analyzing customer reviews...\n")

    try:
        with open(file_name, 'r') as file:
            for review in file:
                analysis = TextBlob(review)
                polarity = analysis.sentiment.polarity

                if polarity > 0:
                    sentiment = "Positive"
                    positive += 1
                elif polarity < 0:
                    sentiment = "Negative"
                    negative += 1
                else:
                    sentiment = "Neutral"
                    neutral += 1

                print(f"Review: {review.strip()}")
                print(f"Sentiment: {sentiment}\n")

        print("Summary Report")
        print("----------------")
        print("Positive reviews:", positive)
        print("Negative reviews:", negative)
        print("Neutral reviews:", neutral)

    except FileNotFoundError:
        print("Reviews file not found.")


if __name__ == "__main__":
    analyze_reviews("reviews.txt")
