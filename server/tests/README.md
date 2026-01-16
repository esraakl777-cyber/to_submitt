# FitTrack API Tests

This directory contains organized HTTP test files for the FitTrack API endpoints.

## Directory Structure

```
tests/
├── create/          # POST endpoints - Creating new resources
├── get/             # GET endpoints - Reading/retrieving resources
├── update/          # PUT/PATCH endpoints - Updating existing resources
└── delete/          # DELETE endpoints - Removing resources
```

## Folder Organization

### 📁 create/
Contains all POST endpoints for creating new resources:
- **members.http** - Create new gym members
- **subscriptions.http** - Create subscriptions for members
- **payments.http** - Create payment records
- **plans.http** - Create membership plans
- **classes.http** - Create gym classes
- **sessions.http** - Register members to class sessions
- **checkins.http** - Record member check-ins
- **workout_plans.http** - Create workout plans with exercises

### 📁 get/
Contains all GET endpoints for retrieving data:
- **members.http** - Get member information
- **subscriptions.http** - Get subscription details and status
- **payments.http** - Get payment records
- **plans.http** - Get membership plans
- **classes.http** - Get gym class information
- **checkins.http** - Get check-in history
- **workout_plans.http** - Get workout plans and items
- **health.http** - API health check endpoint

### 📁 update/
Contains all PUT/PATCH endpoints for updating resources:
- **members.http** - Update member information
- **subscriptions.http** - Freeze/unfreeze subscriptions
- **payments.http** - Update payment status
- **workout_plans.http** - Activate/deactivate workout plans

### 📁 delete/
Contains all DELETE endpoints for removing resources:
- **sessions.http** - Cancel class session registrations

## How to Use

### Using VS Code REST Client Extension

1. Install the "REST Client" extension in VS Code
2. Open any `.http` file
3. Click "Send Request" above each request or use `Ctrl+Alt+R` (Windows/Linux) or `Cmd+Alt+R` (Mac)

### Using curl

You can convert these tests to curl commands:

```bash
curl -X POST http://localhost:5000/api/members \
  -H "Content-Type: application/json" \
  -d '{"full_name":"John Doe","email":"john@example.com","phone":"555-0101","national_id":"1234567890","password":"SecurePass123"}'
```

### Test Order Recommendations

For a complete test workflow:

1. **Setup Phase** (Create):
   - Create plans first (`create/plans.http`)
   - Create members (`create/members.http`)
   - Create subscriptions (`create/subscriptions.http`)
   - Create payments (`create/payments.http`)
   - Create classes (`create/classes.http`)

2. **Verification Phase** (Get):
   - Verify created resources using files in `get/` folder

3. **Modification Phase** (Update):
   - Test updates using files in `update/` folder

4. **Cleanup Phase** (Delete):
   - Remove test data using files in `delete/` folder

## API Base URL

All tests use: `http://localhost:5000/api`

Make sure your Flask application is running before executing tests.

## Notes

- Some tests require existing data (IDs from previous requests)
- Update the IDs in test files based on your actual database records
- The `###` separator in `.http` files allows multiple requests in one file
- Each request can be executed independently

## Examples

### Creating a Member
```http
POST http://localhost:5000/api/members
Content-Type: application/json

{
  "full_name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "555-0101",
  "national_id": "1234567890",
  "password": "SecurePassword123"
}
```

### Getting All Members
```http
GET http://localhost:5000/api/members
```

### Updating a Member
```http
PUT http://localhost:5000/api/members/1
Content-Type: application/json

{
  "full_name": "John Doe Updated",
  "email": "john.updated@example.com",
  "phone": "555-9999",
  "status": "active"
}
```

## Common Response Codes

- `200 OK` - Successful GET, PUT, PATCH requests
- `201 Created` - Successful POST requests
- `400 Bad Request` - Invalid data or validation errors
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server-side errors

## Tips

- Run the health check endpoint first to ensure the API is running
- Use the seed.py script to populate initial test data
- Check response status codes and bodies to verify successful operations
- Keep test data IDs consistent across related tests
