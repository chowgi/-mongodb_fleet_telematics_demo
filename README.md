# MongoDB EROAD Telematics Demo - Jupyter Notebooks

A progressive demo series showing how EROAD can leverage MongoDB Atlas for fleet telematics analytics. Each notebook tells part of a cohesive story from basic fleet analytics to advanced AI-powered search.

## 🚀 Quick Start

### Prerequisites

- MongoDB Atlas account (free tier works)
- Python 3.11+
- UV package manager ([install UV](https://github.com/astral-sh/uv))

### Setup

1. **Clone and navigate to this project:**
   ```bash
   git clone <repository-url>
   cd eroad
   ```

2. **Set up the UV virtual environment:**
   ```bash
   uv venv
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   uv pip install -e .
   ```

4. **Configure environment:**
   ```bash
   cp .env.template .env
   # Edit .env with your MongoDB Atlas connection string and Voyage AI API key
   ```

5. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

## 📚 Demo Story Flow

### Act 1: Fleet Analytics (01_fleet_analytics.ipynb)
Understand your fleet through powerful aggregation pipelines. Calculate max speed per vehicle, identify harsh braking events, and compute driver safety scores. Features interactive visualizations including color-coded driver safety scores and harsh braking incident charts. **This notebook creates a time series collection that will be used in Act 3.**

### Act 2: Geospatial Tracking (02_geospatial_tracking.ipynb)
Location intelligence for real-time fleet management. Find vehicles within proximity, track geofence boundaries, and query by geographic regions. Includes an interactive map visualization of geofence polygons with color-coded vehicle markers.

### Act 3: Time Series Trends (03_timeseries_trends.ipynb)
Discover temporal patterns and anomalies in the telemetry data created in Act 1. Analyze speed trends over time, hourly event distributions, and daily operational patterns. Includes a beautiful 24-hour activity pattern visualization and advanced $setWindowFields moving averages with matplotlib charts. **Note: Run Act 1 first to create the telemetry data.**

### Act 4: Incident Search (04_incident_search.ipynb)
Efficiently find needles in haystacks using MongoDB Atlas Search. Full-text search through 100 incident reports with fuzzy matching and relevance ranking. Demonstrates searching across multiple fields and combining search with filters.

### Act 5: AI-Powered Similarity (05_ai_similarity_search.ipynb)
Leverage vector search to discover similar incidents automatically. Uses the same incident collection from Act 4, enhanced with Voyage AI embeddings. Demonstrates semantic similarity search and how to add embeddings to existing data.

## 🗄️ MongoDB Atlas Setup

### Connection String
Get your connection string from MongoDB Atlas:
1. Go to [Atlas Dashboard](https://cloud.mongodb.com/)
2. Click "Connect" on your cluster
3. Choose "Connect your application"
4. Copy the connection string to your `.env` file

### Atlas Search Index (for Notebook 04)
Navigate to your Atlas cluster → Search → Create Search Index → JSON Editor:

```json
{
  "mappings": {
    "dynamic": false,
    "fields": {
      "description": {
        "type": "string"
      },
      "incident_type": {
        "type": "string"
      }
    }
  }
}
```

### Vector Search Index (for Notebook 05)
Navigate to your Atlas cluster → Search → Create Vector Search Index:

```json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 1024,
      "similarity": "cosine"
    }
  ]
}
```

## 🧪 Running in Google Colab

Each notebook is designed to run standalone in Colab:

1. Upload the `.ipynb` file to Colab
2. Install dependencies in the first cell:
   ```python
  !pip install pymongo voyageai faker python-dotenv matplotlib pandas folium
  ```
3. Add your API keys when prompted
4. Run all cells sequentially

## 📊 Mock Data

The demo notebooks create realistic EROAD telematics data:
- **Notebook 1**: Creates 25 vehicles, 20 drivers, and ~2,700 telemetry events (300-500 events/day over 7 days) in a time series collection
- **Notebook 2**: Creates 30 vehicle locations with geospatial coordinates
- **Notebook 3**: Uses the telemetry data from Notebook 1 for time series analysis with advanced window functions
- **Notebook 4**: Creates 100 incident reports with detailed descriptions using realistic templates (distributed across Mechanical Failure, Collision, Maintenance, and Safety Event types)
- **Notebook 5**: Enhances the same incident collection from Notebook 4 with Voyage AI embeddings for semantic search
- **Locations**: New Zealand-focused coordinates across 15 major locations
- **Incident Templates**: 51 unique incident descriptions covering various scenarios

## 🧹 Cleanup

Each notebook includes a cleanup cell at the end to remove test collections. Collections are prefixed with `fleet_demo_*` for easy identification.

## 📊 Visualizations

The notebooks include professional matplotlib visualizations:
- **Driver Safety Scores**: Color-coded risk levels (red/yellow/green) showing top 15 problematic drivers
- **Harsh Braking Events**: Horizontal bar chart with gradient colors for quick driver identification
- **24-Hour Activity Pattern**: Time series bar chart showing fleet activity throughout the day with peak hour identification
- **Moving Averages**: Advanced $setWindowFields demonstration with time-based sliding windows

## 📖 Use Cases

Perfect for:
- MongoDB Atlas feature demonstrations
- Customer technical walkthroughs
- Training and onboarding sessions
- Proof-of-concept development
- Product capability showcases
- Data visualization and analytics presentations

## 📝 Notes

- All data is mock/synthetic for demonstration purposes
- Real EROAD implementation would use MCP for database operations
- Production scenarios would include authentication, error handling, and connection pooling
- Notebooks generate ~10x more data than originally designed for better statistical analysis
- Incident data is defined in `incident_data.py` module for reusability and maintainability
- Notebooks 4 and 5 share the same incident collection to demonstrate incremental feature addition

