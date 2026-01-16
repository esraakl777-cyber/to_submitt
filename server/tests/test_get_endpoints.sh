#!/bin/bash

# FitTrack API Test Script
# Tests all GET endpoints

BASE_URL="http://127.0.0.1:5000/api"

echo "========================================"
echo "Testing FitTrack API - GET Endpoints"
echo "========================================"
echo ""

# Function to test endpoint
test_endpoint() {
    local name="$1"
    local endpoint="$2"
    echo "Testing: $name"
    echo "URL: $BASE_URL$endpoint"
    response=$(curl -s -w "\n%{http_code}" "$BASE_URL$endpoint")
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')
    
    if [ "$http_code" = "200" ]; then
        echo "✓ Status: $http_code"
        echo "$body" | python3 -m json.tool 2>/dev/null || echo "$body"
    else
        echo "✗ Status: $http_code"
        echo "$body"
    fi
    echo "----------------------------------------"
    echo ""
}

# Health
test_endpoint "Health Check" "/health"

# Members
test_endpoint "All Members" "/members"
test_endpoint "Member 1" "/members/1"
test_endpoint "Member 2" "/members/2"

# Plans
test_endpoint "All Plans" "/plans"
test_endpoint "Plan 1" "/plans/1"
test_endpoint "Plan 2" "/plans/2"

# Subscriptions
test_endpoint "Member 1 Subscriptions" "/members/1/subscriptions"
test_endpoint "Member 2 Subscriptions" "/members/2/subscriptions"
test_endpoint "Member 1 Subscription Status" "/members/1/subscription-status"
test_endpoint "Member 2 Subscription Status" "/members/2/subscription-status"

# Payments
test_endpoint "All Payments" "/payments"

# Classes
test_endpoint "All Classes" "/classes"
test_endpoint "Class 1" "/classes/1"
test_endpoint "Class 2" "/classes/2"
test_endpoint "Class 1 Participants" "/classes/1/participants"
test_endpoint "Class 2 Participants" "/classes/2/participants"
test_endpoint "Class 1 Stats" "/classes/1/stats"
test_endpoint "Class 2 Stats" "/classes/2/stats"

# Check-ins
test_endpoint "All Check-ins" "/checkins"

# Workout Plans
test_endpoint "Member 1 Workout Plans" "/members/1/workout-plans"
test_endpoint "Member 2 Workout Plans" "/members/2/workout-plans"
test_endpoint "Member 1 Active Workout Plan" "/members/1/workout-plans/active"
test_endpoint "Member 2 Active Workout Plan" "/members/2/workout-plans/active"
test_endpoint "Workout Plan 1 Items" "/workout-plans/1/items"
test_endpoint "Workout Plan 2 Items" "/workout-plans/2/items"
test_endpoint "Workout Item 1" "/workout-items/1"
test_endpoint "Workout Item 2" "/workout-items/2"

echo "========================================"
echo "Test completed!"
echo "========================================"
