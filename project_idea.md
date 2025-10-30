**Prompt for Agent:**

Please generate simple Python scripts, using mock data relevant to EROAD telematics (fleet management, vehicle tracking, driver behavior, etc.), that can be run easily in Google Colab. Each script should include:

1. **Mock Data Generation:** Code that generates a small sample of fleet/vehicle/driver data (CSV or JSON, no more than a few hundred rows).
2. **MongoDB Demo Capabilities:** For each of the following, write clear, simple Python code examples (using `pymongo` or appropriate packages):
    - **Aggregation Pipelines:** Example queries for computing things like max speed per vehicle, average temperature, or counting harsh braking events.
    - **Geospatial Queries:** Show a query to find vehicles within a radius of a point, using latitude/longitude from the mock data.
    - **Time Series Handling:** Structure data and queries suitable for time series—e.g., querying data in a date range or building a time-windowed summary.
    - **Atlas Search:** Simulate basic full-text search—e.g., searching vehicle incident reports or driver comments.
    - **Vector Search:** (If possible with available packages) Simulate storing embedding vectors and doing a nearest-neighbor search for a use case like finding similar incidents or routes.
3. **Keep It Simple:** Prioritize clarity and ease of understanding over complexity. Each script should be short, well-commented, and runnable independently. Avoid unneeded abstractions or large frameworks.
4. **Output:** Include both the mock data generation and example queries in each script. Use simple (but realistic) field names and values relevant to EROAD fleet telematics applications.

**Summary:**

- Keep examples small and practical for quick demonstrations
- Use realistic field names (vehicle_id, timestamp, location, speed, event_type, etc.)
- Each capability (aggregation, geospatial, time series, Atlas/Vector Search) should have its own, clear example
- Suitable for direct use in MongoDB Python tutorials and customer demos
