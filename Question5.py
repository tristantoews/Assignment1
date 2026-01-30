import math

# 1. create the circle area function
def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):
   # 2. validate both integers are postive
    if radiusOfCircle1 <= 0 or radiusOfCircle2 <= 0:
        return "ERROR: Both radii must be positive"

    # 3. validate both are integers
    if radiusOfCircle1 % 1 != 0 or radiusOfCircle2 % 1 != 0:
        return "ERROR: Both radii must be integers"

    # 4. compute areas
    area1 = math.pi * (radiusOfCircle1 ** 2)
    area2 = math.pi * (radiusOfCircle2 ** 2)

   # 5. return the percentage of the larger circle covered by the smaller
    if area1 > area2:
        coverage = (area2 / area1) * 100
    else:
        coverage = (area1 / area2) * 100

    return f"{coverage}%"



