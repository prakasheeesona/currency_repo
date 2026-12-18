import csv
import json
input_file = 'reviews.csv'
output_file = 'review_analysis.json'
positive_words = {'good', 'great', 'excellent','amazing', 'fantastic', 'love', 'awesome', 'best', 'perfect', 'wonderful'}
negative_words = {'bad', 'poor', 'terrible', 'awful', 'worst', 'hate', 'disappointing', 'horrible', 'unacceptable', 'mediocre'}
results=[]
try:
    with open(input_file, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
              customer=row['Customer']
              review=row['review_text']
              words=review.lower().replace(",","").split()
              positive_matches=set(words).intersection(positive_words)
              negative_matches=set(words).intersection(negative_words)

            # review_text = row['review_text'].lower()
            # positive_count = sum(word in review_text for word in positive_words)
            # negative_count = sum(word in review_text for word in negative_words)
            # sentiment = 'neutral'
              if len(positive_matches) > len(negative_matches):
                 sentiment = 'positive'
              elif len(negative_matches) > len(positive_matches):
                 sentiment = 'negative'
            
              else:
                 sentiment = 'neutral'            
              results.append({
                    'Customer': row['Customer'],
                     'review_text': row['review_text'],
                     'sentiment': sentiment
              })
            
            
            
except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
except KeyError as e:
        print(f"Error: Missing expected column in CSV file: {e}")
except Exception as e:
        print(f"An unexpected error occurred: {e}")
else:
        with open(output_file, 'w') as jsonfile:
            json.dump(results, jsonfile, indent=4)
        print(f"Sentiment analysis completed. Results saved to '{output_file}'.")   

