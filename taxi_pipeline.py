"""REST API source for NYC taxi data.

API: https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api
- Paginated JSON, 1,000 records per page
- Pagination stops when an empty page is returned
"""

import dlt
from dlt.sources.rest_api import rest_api_resources
from dlt.sources.rest_api.typing import RESTAPIConfig


@dlt.source
def taxi_pipeline():
    """Define dlt resources from the NYC taxi REST API."""
    config: RESTAPIConfig = {
        "client": {
            "base_url": "https://us-central1-dlthub-analytics.cloudfunctions.net/",
        },
        "resource_defaults": {
            "write_disposition": "append",
            "endpoint": {
                "params": {
                    "limit": 1000,
                },
                "paginator": {
                    "type": "offset",
                    "limit": 1000,
                    "offset": 0,
                    "total_path": None,
                    "stop_after_empty_page": True,
                },
            },
        },
        "resources": [
            {
                "name": "trips",
                "endpoint": {
                    "path": "data_engineering_zoomcamp_api",
                    "method": "GET",
                    # Response is a root-level array of trip objects
                    "data_selector": "$",
                },
            },
        ],
    }

    yield from rest_api_resources(config)


pipeline = dlt.pipeline(
    pipeline_name="taxi_pipeline",
    destination="duckdb",
    dataset_name="nyc_taxi",
    progress="log",
)


if __name__ == "__main__":
    load_info = pipeline.run(taxi_pipeline())
    print(load_info)
