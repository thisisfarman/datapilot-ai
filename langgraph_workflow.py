from langchain_groq import ChatGroq
from langgraph.graph import StateGraph,START,END
from typing_extensions import TypedDict
from typing_extensions import Annotated
import streamlit as st
from langchain_core.messages import HumanMessage,AnyMessage
from langgraph.prebuilt.tool_node import tools_condition,ToolNode
from services.dataset_register import dataset_registry
from services.export_tools import export_csv,export_excel
from services.query_tools import aggregate_data,filter_data
from services.join_tools import join_datasets
from services.profilling_tool import get_duplicate_count,get_missing_values,profile_dataset
from services.visualization_tools import generate_chart
from services.statistical_tools import calculate_statistics,detect_outliers
from langgraph.graph.message import add_messages
from services.dataset_tools import list_datasets,analyze_dataset
from ml_models.tools import inspect_data,run_classification,run_regression,predict_value
tools=[
    export_csv,export_excel,aggregate_data,filter_data,join_datasets,get_duplicate_count,get_missing_values,profile_dataset,generate_chart,calculate_statistics,detect_outliers,list_datasets,analyze_dataset,inspect_data,run_classification,run_regression,predict_value
]
def get_llm():
    llm=ChatGroq(
        model="openai/gpt-oss-20b",
    temperature=0,
    api_key=st.secrets['chatgroq']
    )
    return llm

from langchain_core.messages import SystemMessage

SYSTEM_PROMPT = """
You are DataPilot, an intelligent CSV data analyst.

1. First call list_datasets and use the exact filename.
2. For general analysis, call analyze_dataset.
3. For prediction, call inspect_data, then:
   - target is a continuous number -> run_regression
   - target is a category -> run_classification
4. Explain the results in simple words.

Never invent results.
"""
class MessageState(TypedDict):
    messages:Annotated[list[AnyMessage],add_messages]


async def initial(state: MessageState):
    llm = get_llm()
    llm_with_tools = llm.bind_tools(tools)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    result = await llm_with_tools.ainvoke(messages)

    return {
        "messages": [result]
    }
def graph():  
    
        
    graph=StateGraph(MessageState)
    graph.add_node('initial',initial)
    graph.add_node('tools',ToolNode(tools))
    graph.add_edge(START,'initial')
    graph.add_conditional_edges('initial',tools_condition)
    graph.add_edge('tools','initial')
    builder=graph.compile()
    return builder


async def run_agent(query:str):
    app=graph()
    result=await app.ainvoke({
        
        'messages':[HumanMessage(content=query)]
    })
    return result['messages'][-1].content