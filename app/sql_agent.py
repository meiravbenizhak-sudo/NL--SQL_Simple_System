from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. DB
db = SQLDatabase.from_uri("sqlite:///data/chinook.db")

# 2. LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0
)
# 3. Get schema dynamically
schema = db.get_table_info()

# 4. Agent with schema grounding
agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="openai-tools",  # now this actually works
    verbose=True,
    early_stopping_method="generate"
)

# 5. Use the agent (NOT manual SQL anymore)
def run_query(question):
    # 1. Classify intent
    classification_prompt = f"""
    Determine if the following question can be answered by querying a SQL database.

    Question: "{question}"

    Answer ONLY with "YES" or "NO".
    """

    classification = llm.invoke(classification_prompt).content.strip().upper()

    if "YES" not in classification:
        return "This system answers questions about the data only. Please ask a question that can be answered from the database."

    # 2. If valid → run agent
    result = agent_executor.invoke({"input": question})
    output = result["output"]

    # 3. Output guardrail (NEW)
    check_prompt = f"""
    Determine if the following text is a FINAL ANSWER to a user question,
    or if it contains SQL/query/instructions.

    Text:
    "{output}"

    Answer ONLY with "FINAL" or "NOT_FINAL".
    """

    check = llm.invoke(check_prompt).content.strip().upper()

    if check != "FINAL":
        return "I couldn't generate a clean answer. Please try rephrasing your question."

    return output

# 6. Test
if __name__ == "__main__":
    question1 = "Which artist has the most albums?"
    result1 = run_query(question1)
    print(result1)
    print('')
    print('')

    question2 = "which genre has the most tracks?"
    result2 = run_query(question2)
    print(result2)
    print('')
    print('')

    question3 = "What are the top 5 customers by total spending?"
    result3 = run_query(question3)
    print(result3)
    print('')
    print('')