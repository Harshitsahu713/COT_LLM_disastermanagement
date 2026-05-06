# Simple RAG integration placeholder
def retrieve_context(query):
    # In real setup, you would search a vector DB here
    if "flood" in query.lower():
        return "Use flood risk mapping dataset and DEM raster for hydrological modeling."
    if "site" in query.lower():
        return "Use land use and slope analysis for site selection."
    return "Use basic GIS operations like overlay and buffer."
