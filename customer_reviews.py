name=input("Enter your name: ")
review=input("Enter your review: between 1 and 5")
MAX_RATING=5
confidence=int(review)/MAX_RATING
good_review=confidence>=0.8
bad_review=confidence<0.8

print(f"customer_name {name} \t had made a reivew {review} and it has confidence of {confidence} and it is a good review {good_review}")