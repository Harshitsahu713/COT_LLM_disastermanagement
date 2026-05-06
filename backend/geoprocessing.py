import sys, os, json
#  Fix import path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.utils.logger import get_logger

logger = get_logger("GeoProcessing")

def process_geodata(vector_path=None, raster_path=None):
    """
    Dummy geoprocessing function for testing.
    You can replace this with real GIS logic later.
    """
    try:
        if vector_path and raster_path:
            file_description = f"vector file {vector_path} and raster file {raster_path}"
        elif vector_path:
            file_description = f"vector file {vector_path}"
        elif raster_path:
            file_description = f"raster file {raster_path}"
        else:
            logger.info("No geospatial file provided.")
            return "No geospatial inputs provided."

        logger.info(f"Processing geospatial file(s): {file_description}")

        # Simulated geoprocessing output
        summary = (
            f"Processed {file_description}; "
            "detected 1 layer, extracted 50 features, coordinate system WGS84."
        )
        return summary

    except Exception as e:
        error_message = f"Error in geoprocessing: {str(e)}"
        logger.error(error_message)
        return error_message


if __name__ == "__main__":
    # Local test mode
    response = process_geodata("sample_data/sample_shapefile.shp")
    print(json.dumps(response, indent=4))
