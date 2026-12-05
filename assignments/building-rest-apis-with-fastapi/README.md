# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API using the FastAPI framework that creates, reads, updates, and deletes items. You will practice defining routes, validating request data, returning proper HTTP status codes, and testing your API with FastAPI's built-in interactive documentation.

## 📝 Tasks

### 🛠️ Set Up a FastAPI Project and Create the First Endpoint

#### Description
Install FastAPI and an ASGI server, then create a small app with a root endpoint that returns a welcome message. Start the server and confirm the endpoint works in your browser.

#### Requirements
Completed program should:

- Install `fastapi` and `uvicorn` in a virtual environment
- Define a `GET /` endpoint that returns a JSON welcome message
- Run the app with `uvicorn` and load the endpoint in a browser

### 🛠️ Create Item Endpoints with Path and Query Parameters

#### Description
Add endpoints that return a single item by its ID and return a list of items filtered by an optional query parameter. Store items in a Python list or dictionary for now.

#### Requirements
Completed program should:

- Define a `GET /items/{item_id}` endpoint that returns one item
- Define a `GET /items` endpoint that accepts an optional query parameter (for example, `max_price`) and filters the results
- Use Python type hints on every path and query parameter

#### Example

```text
GET /items/1
→ {"id": 1, "name": "Notebook", "price": 3.5}
```

### 🛠️ Validate Request Bodies with Pydantic and Build CRUD Operations

#### Description
Create a Pydantic model that describes an item. Use it to validate data sent to a `POST` endpoint that adds new items, and add endpoints to update and delete existing items.

#### Requirements
Completed program should:

- Define an `Item` model with Pydantic that includes at least a name and a price
- Define a `POST /items` endpoint that accepts an `Item` in the request body and returns it with a new ID
- Define a `PUT /items/{item_id}` endpoint that replaces an existing item
- Define a `DELETE /items/{item_id}` endpoint that removes an item
- Reject invalid request bodies (for example, a missing name or a non-numeric price) automatically with a validation error

### 🛠️ Handle Errors with Correct Status Codes and Test the API

#### Description
Make your API respond correctly when a client asks for something that does not exist or sends bad data. Then use the interactive documentation at `/docs` to test each endpoint.

#### Requirements
Completed program should:

- Return a `404 Not Found` status when an item ID does not exist, using `HTTPException`
- Return a `201 Created` status for successful `POST` requests
- Successfully call every endpoint from the `/docs` page and record one example response for each
