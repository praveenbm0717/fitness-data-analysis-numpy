import numpy as np

data = np.genfromtxt("fit.txt", delimiter="\t", dtype=str, skip_header=1)

date = data[:,0].astype(str)
step_count = data[:,1].astype(int)
mood = data[:,2].astype(str)
calories_burned = data[:,3].astype(int)
hours_of_sleep = data[:,4].astype(int)
active = data[:,5].astype(str)

#What is the average step count on "Active" days?
average_step_count = np.mean(step_count[active == "Active"])
print(f"Average step count on 'Active' days is {round(average_step_count,2)}")


#How many days had more than 5000 steps and burned more than 150 calories?
no_of_days = date[(step_count>5000) & (calories_burned>150)].size
print(f"No of days had more than 5000 steps and burned more than 150 calories is {no_of_days}")

#What percentage of days had a "Sad" mood
no_of_sad_days = date[mood == "Sad"].size
tot_no_of_days = date.size
percentage_of_sad_days = (no_of_sad_days/tot_no_of_days) * 100
print(f"Percentage of days had a 'Sad' mood : {round(percentage_of_sad_days,2)}")

#What is the maximum number of steps taken on days with less than 6 hours of sleep?
max_steps = np.max(step_count[hours_of_sleep<6])
print(f"Maximum number of steps taken on days with less than 6 hours of sleep {max_steps}")


#What are the average calories burned per hour of sleep on "Inactive" days?
inactive = (active == "Inactive") & (calories_burned > 0)

total_cal = np.sum(calories_burned[inactive])
total_sleep = np.sum(hours_of_sleep[inactive])

avg = total_cal / total_sleep
print(avg)


#On how many days was the mood "Sad" and sleep less than the median sleep?
median_sleep  = np.median(hours_of_sleep)
sad_days =  date[(mood == "Sad")&(hours_of_sleep<median_sleep)].size
print(f"No of dayswas the mood 'Sad' and sleep less than the median sleep : {sad_days}")

#What is the standard deviation of step count only for "Happy" mood days?
std_div = np.std(step_count[mood == "Happy"])
print(f"standard deviation of step count only for 'Happy' mood days is {round(std_div,2)}")
#What is the longest streak (in days) where 'Inactive' days had calories burned less than the daily mean across the full dataset?
mean_cal = np.mean(calories_burned)
mask = (active == "Inactive") & (calories_burned<mean_cal)

mx=0
cur = 0

for val in mask:
    if val == True:
        cur+=1
        mx = max(cur,mx)
    else:
        cur = 0

print(f"Longest streak where 'Inactive' days had calories burned less than the daily mean across the full dataset is {mx} ")

#On days when the person was 'Sad' and burned fewer than average calories, what is the median step count?
avg_cal_burned = np.mean(calories_burned)
mask1 = (mood == "Sad") & (calories_burned<avg_cal_burned)
med_step_count = np.median(step_count[mask1])
print(f"when the person was 'Sad' and burned fewer than average calories, median step count is {med_step_count}")

#How many days had below-median step count, above-average sleep, and the mood was not 'Sad'?
med_step = np.median(step_count)
avg_sleep = np.mean(hours_of_sleep)
mask2 = (step_count<med_step) & (hours_of_sleep > avg_sleep) & (mood!="Sad")
num_of_days = date[mask2].size
print(f"{num_of_days} days")