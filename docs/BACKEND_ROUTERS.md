# Backend Routers Documentation

## Overview

All API endpoints are prefixed with `/api/v1`.

## Authentication (`/api/v1/auth`)

- `POST /login` - Login with email and password
- `POST /refresh` - Refresh access token
- `GET /me` - Get current user information
- `POST /logout` - Logout (client-side token removal)

## Users (`/api/v1/users`)

- `GET /` - List all users (with roles)
- `POST /` - Create new user
- `GET /{user_id}` - Get specific user

**Required Role**: ICT Admin

## Students (`/api/v1/students`)

- `GET /?search={query}` - List students with optional search
- `POST /` - Create new student
- `GET /{student_id}` - Get specific student

## Staff (`/api/v1/staff`)

- `GET /?search={query}&department={dept}` - List staff with optional filters
- `POST /` - Create new staff member
- `GET /{staff_id}` - Get specific staff
- `PATCH /{staff_id}` - Update staff information

## Documents (`/api/v1/documents`)

- `GET /?status={status}&search={query}` - List documents
- `POST /` - Create new document (draft)
- `GET /{document_id}` - Get specific document
- `PATCH /{document_id}` - Update document (only if draft)
- `POST /{document_id}/submit` - Submit for approval
- `POST /{document_id}/approve` - Approve/reject document
- `POST /{document_id}/issue` - Issue document (generate PDF with QR)

**Workflow**: Draft → Review → Approved → Issued

## Meetings (`/api/v1/meetings`)

- `GET /?status={status}&upcoming={bool}` - List meetings
- `POST /` - Create new meeting
- `GET /{meeting_id}` - Get specific meeting
- `POST /{meeting_id}/attendees` - Add attendee
- `POST /{meeting_id}/attendance` - Mark attendance
- `POST /{meeting_id}/minutes` - Create meeting minutes
- `POST /{meeting_id}/approve-minutes` - Approve minutes

## Transcripts (`/api/v1/transcripts`)

- `GET /requests?status={status}` - List transcript requests
- `POST /requests` - Create transcript request (student)
- `GET /requests/{request_id}` - Get specific request
- `POST /requests/{request_id}/pay` - Mark payment received
- `POST /requests/{request_id}/approve` - Approve and issue transcript
- `POST /requests/{request_id}/dispatch` - Mark as dispatched

**Workflow**: Submitted → In Review → Approved → Issued → Dispatched

## Correspondence (`/api/v1/correspondence`)

- `GET /?search={query}&status={status}` - List correspondence
- `POST /` - Create new correspondence record
- `GET /{correspondence_id}` - Get specific correspondence

## Analytics (`/api/v1/analytics`)

- `GET /summary` - Get dashboard summary statistics

## Public Verification (`/api/v1/verify`)

- `GET /verify/{token}` - Public document verification (HTML response)

## Response Format

All endpoints return JSON (except verification which returns HTML):

```json
{
  "id": "uuid",
  "field": "value"
}
```

Error responses:

```json
{
  "detail": "Error message"
}
```

## Authentication

Most endpoints require JWT authentication. Include the token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Pagination

List endpoints support pagination with `skip` and `limit` query parameters:

```
GET /api/v1/students?skip=0&limit=20
```

## Filtering

Most list endpoints support optional filtering:

- `search` - Search across relevant fields
- `status` - Filter by status
- `department` - Filter by department
- Other entity-specific filters

## Examples

### Create Student

```bash
POST /api/v1/students
{
  "dli": "DLI0001",
  "surname": "Adebayo",
  "firstname": "Olumide",
  "faculty": "Science",
  "department": "Computer Science",
  "programme": "B.Sc Computer Science",
  "level": "400"
}
```

### Create Document

```bash
POST /api/v1/documents
{
  "title": "Circular on Examination Timetable",
  "category": "circular",
  "body_html": "<p>This is the content...</p>"
}
```

### Approve Document

```bash
POST /api/v1/documents/{id}/approve
{
  "action": "approve",
  "comment": "Looks good"
}
```

### Submit Transcript Request

```bash
POST /api/v1/transcripts/requests
{
  "student_id": "uuid",
  "destination_type": "school",
  "destination_address": "Full address",
  "fee_amount": 5000.00
}
```


