import csv

from pathlib import Path

csv_path = Path(__file__).parent / "test_inputs.csv"
with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
    creator_data = [
    {
        "channelUsername": row["channelUsername"],
        "likes": int(row["likes"]),
        "numberOfSubscribers": int(row["numberOfSubscribers"]),
        "viewCount": int(row["viewCount"]),
        "Quality Scores": int(row["Quality Scores"])
    }
    for row in rows
]
    
def popular_creators(creator_data):
    result = []
    min_sub = 4000
    for creator in creator_data:
        if creator["numberOfSubscribers"] > min_sub:
            result.append(creator)
    return result
    
print(popular_creators(creator_data))
  

# average likes/views - sum of x /  len of x
# total of likes/views -  sum of x
# Botting function - if a creator has more than 100 views
#   it will then be evaluated for view botting which if likes is less than x percent of value of views

def avergage_likes(creator_data):
    avergage = sum(creator_data["likes"]) / len(sum(creator_data["likes"]))
    for creator in creator_data:
        # set a cap for average likes. If a creator has over 2 instances, average likes. Else. print likes
        if len(creator["channelUsername"]) < 2:
            return creator_data["likes"]
    return avergage
# Getting TypeError: list indices must be integers or slices, not str. 
print(avergage_likes(creator_data))