#!/bin/bash

# FitTrack Quick Test Script
# This script tests the main functionality of the application

echo "================================"
echo "FitTrack API Testing"
echo "================================"
echo ""

BASE_URL="http://localhost:5000/api"

echo "1. Testing Health Endpoint..."
curl -s $BASE_URL/health | python3 -m json.tool
echo ""

echo "2. Getting All Members..."
curl -s $BASE_URL/members | python3 -m json.tool
echo ""

echo "3. Getting Member by ID (1)..."
curl -s $BASE_URL/members/1 | python3 -m json.tool
echo ""

echo "4. Getting All Plans..."
curl -s $BASE_URL/plans | python3 -m json.tool
echo ""

echo "5. Getting Member Subscriptions (member_id=1)..."
curl -s $BASE_URL/subscriptions/member/1 | python3 -m json.tool
echo ""

echo "6. Testing Login (Authentication)..."
curl -s -X POST $BASE_URL/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "dana@example.com", "password": "Aa1!aaaa"}' | python3 -m json.tool
echo ""

echo "================================"
echo "✅ All Tests Completed!"
echo "================================"
