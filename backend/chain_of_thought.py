import json
from backend.model_config import llm_generate
from backend.geoprocessing import process_geodata
from backend.utils.logger import get_logger

logger = get_logger("ChainOfThought")

def analyze_query_with_chain_of_thought(query, vector_path=None, raster_path=None):
    logger.info(f"Received query: {query}")
    reasoning_steps = []
    try:
        # Step 1: Process geo data if available
        geo_summary = ""
        if vector_path or raster_path:
            geo_summary = process_geodata(vector_path, raster_path)
            reasoning_steps.append(f"Geospatial data processed: {geo_summary}")
        
        # Step 2: Prepare LLM prompt
        prompt = (
            f"Query: {query}\n"
            f"Geospatial Context: {geo_summary}\n"
            "Explain step-by-step reasoning and give a final analytical conclusion."
        )

        # Step 3: Call LLM
        response_text = llm_generate(prompt)
        if not response_text:
            response_text = "⚠️ Model returned no content."

        reasoning_steps.append("LLM successfully generated the analysis.")

        return {
            "reasoning": "\n".join(reasoning_steps),
            "final_result": response_text
        }

    except Exception as e:
        logger.error(f"Error in chain-of-thought: {e}")
        return {
            "reasoning": "\n".join(reasoning_steps),
            "final_result": f"❌ Error: {e}"
        }
