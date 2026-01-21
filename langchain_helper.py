import os
from dotenv import load_dotenv

# Essential 2026 Import
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load your .env file
load_dotenv()

# gemini-2.5-flash is the successor to gemini-1.5-flash and active now
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

def generate_restaurant_name_and_items(cuisine):
    # prompt 1 : The Name
    name_prompt = PromptTemplate.from_template(
    "Suggest 10 unique and catchy names for a {cuisine} restaurant. "
    "Return ONLY the names as a comma-separated list. No explanation, no numbering."
    )

    # prompt 2 : the menu
    menu_prompt = PromptTemplate.from_template(
        "List 5 menu items for a {restaurant_name} restaurant. Return the items as a comma-separated list."
    )

    # building simple chains
    name_chain = name_prompt | llm | StrOutputParser()
    menu_chain = menu_prompt | llm | StrOutputParser()

    # get Results
    restaurant_name = name_chain.invoke({"cuisine": cuisine}).strip()
    menu_items = menu_chain.invoke({"restaurant_name": restaurant_name}).strip()

    return {
        "restaurant_name": restaurant_name,
        "menu_items": menu_items
    }

# FIXED: Moved to the left margin to prevent IndentationError
if __name__ == "__main__":
    print("---2026 Environment check (conda + python 3.10)---")
    try:
        # Final test using 2.5 series
        res = llm.invoke("are you there?")
        print(f"LLM Response: {res.content}")
    except Exception as e:
        print(f"Error invoking LLM: {e}")