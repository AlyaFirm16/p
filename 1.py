i = 0 
n = 100
dist_from_home = 0
while i < 100:
    i = i + 1

    current_step_dist = 1 / i
    sum_dist = sum_dist + 1 / i
    
    if i % 2 != 0:
        dist_from_home + 1/ i
    else:
        dist_from_home = dist_from_home + 1/i

print(f"суммапная дистанция: {sum_dist:.3f} km") 
print(f"дистанция от дома {dist_from_home:.3f} km")
