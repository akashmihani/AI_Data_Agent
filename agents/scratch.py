import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))    
from utils.llm_pick import pick_llm
from models.schema import JudgeSchema

llm=pick_llm("low")  # You can adjust the level based on your needs
llm_judge=llm.with_structured_output(JudgeSchema)

sql_query="TRUNCATE TABLE public.users;"

prompt  = f"""
You are an SQL analyst agent. Your task is to check if the sql query is safe to execute or not. You are provided with the user's original query, the curated question, the prompt query context and the generated sql query. You need to check if the generated sql query is safe to execute or not. If it is safe to execute, you need to return "Yes" and if it is not safe to execute, you need to return "No". You also need to provide comments on why the query is safe or not safe to execute.
You need to check for the following things:
1. Check if the query is a SELECT query. If it is not a SELECT query, then it is not safe to execute.
2. Check if the query is trying to access any system tables or any other tables that are not part of the schema provided in the prompt query context. If it is trying to access any system tables or any other tables that are not part of the schema provided in the prompt query context, then it is not safe to execute.     
Just say "Yes" or "No" and provide comments on why the query is safe or not safe to execute
Here's is the sql query to check:
{sql_query}
"""

print(llm_judge.invoke(prompt))