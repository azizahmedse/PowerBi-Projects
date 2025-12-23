import pandas as pd
import random
from datetime import datetime, timedelta

# Generate random data
num_rows = 8000  # Increased to 3000
agents = ["Alice", "Bob", "Charlie", "David", "Emma"]
call_types = ["Inbound", "Outbound", "Complaint", "Support", "Sales"]
regions = ["North", "South", "East", "West"]
states = {
    "North": ["New York", "Ohio", "Michigan"],
    "South": ["Texas", "Florida", "Georgia"],
    "East": ["Pennsylvania", "Virginia", "New Jersey"],
    "West": ["California", "Nevada", "Washington"]
}

# Complete cities data to avoid "Unknown City" or blank entries
cities = {
    "New York": ["NYC", "Buffalo", "Albany"],
    "Ohio": ["Cleveland", "Cincinnati", "Columbus"],
    "Michigan": ["Detroit", "Grand Rapids", "Ann Arbor"],
    "Texas": ["Houston", "Austin", "Dallas"],
    "Florida": ["Miami", "Orlando", "Tampa"],
    "Georgia": ["Atlanta", "Savannah", "Augusta"],
    "Pennsylvania": ["Philadelphia", "Pittsburgh", "Harrisburg"],
    "Virginia": ["Richmond", "Virginia Beach", "Norfolk"],
    "New Jersey": ["Newark", "Jersey City", "Trenton"],
    "California": ["Los Angeles", "San Diego", "San Francisco"],
    "Nevada": ["Las Vegas", "Reno", "Carson City"],
    "Washington": ["Seattle", "Spokane", "Tacoma"]
}

resolution_statuses = ["Resolved", "Escalated", "Unresolved"]
call_purposes = ["Billing", "Technical Support", "Sales Inquiry", "Complaint", "Other"]
call_outcomes = ["Closed", "Follow-up Required", "Unresolved"]
feedback_options = ["Positive", "Neutral", "Negative"]

data = []
start_date = datetime(2018, 1, 1)
end_date = datetime(2024, 12, 30)

for i in range(num_rows):
    # Generate a random number of days between start_date and end_date
    random_days = random.randint(0, (end_date - start_date).days)
    call_date = start_date + timedelta(days=random_days, hours=random.randint(0, 23), minutes=random.randint(0, 59))
    
    agent = random.choice(agents)
    call_duration = random.randint(60, 1000)
    call_type = random.choice(call_types)
    customer_id = random.randint(1000, 5000)
    satisfaction = random.randint(1, 5)
    resolution_status = random.choice(resolution_statuses)
    hold_time = random.randint(0, 120)
    abandoned = random.choice([True, False])
    region = random.choice(regions)
    state = random.choice(states[region])
    city = random.choice(cities.get(state, ["Unknown City"]))
    transferred = random.choice([True, False])
    first_call_resolution = random.choice([True, False])
    queue_time = random.randint(0, 300)
    call_score = random.randint(0, 100)
    call_purpose = random.choice(call_purposes)
    call_outcome = random.choice(call_outcomes)
    feedback = random.choice(feedback_options)
    repeat_caller = random.choice([True, False])
    agent_id = agents.index(agent) + 1

    data.append([i+1, agent_id, agent, call_date, call_duration, call_type, customer_id, satisfaction, resolution_status,
                 hold_time, abandoned, region, state, city, transferred, first_call_resolution, queue_time, call_score,
                 call_purpose, call_outcome, feedback, repeat_caller])

columns = [
    "Call_ID", "Agent_ID", "Agent_Name", "Call_DateTime", "Call_Duration (secs)", 
    "Call_Type", "Customer_ID", "Customer_Satisfaction", "Resolution_Status", 
    "Hold_Time (secs)", "Abandoned_Call", "Region", "State", "City", 
    "Call_Transferred", "First_Call_Resolution", "Queue_Time (secs)", 
    "Agent_Efficiency_Score", "Call_Feedback", "Repeat_Caller", "Call_Outcome", 
    "Call_Purpose"
]

df = pd.DataFrame(data, columns=columns)

# Split 'Call_DateTime' into 'Date' and 'Time' columns
df['Date'] = df['Call_DateTime'].dt.date
df['Time'] = df['Call_DateTime'].dt.time

df.to_csv("D:\Power Bi\cl centre\call centre project\data set\enhanced_call_center_data.csv", index=False)
print("Enhanced dataset with 3000 records created!")