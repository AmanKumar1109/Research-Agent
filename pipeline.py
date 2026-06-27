from asyncio import base_events
from asyncio import base_events
from asyncio import base_events
from agents import build_search_agent ,build_reader_agent,writer_chain,critic_chain


def run_research_pipeline(topic:str)->dict:
    state = {}

    #search agent working
    print("\n"+"="*50)
    print("search agent is working...")
    print("\n"+"="*50)

    search_agent = build_search_agent()
    search_result=search_agent.invoke(
        {
            "messages":[("user",f"find recent,reliable and detailed information about: {topic}")]
        }

    )
    state["search_result"]=search_result['messages'][-1].content
    print("\n searchresult : ",state["search_result"])
    
    #step 2 -reader agent 
    print("\n"+"="*50)
    print("reader agent is scrappping the web for top resources...")
    print("\n"+"="*50)
    reader_agent = build_reader_agent()
    reader_agent_result = reader_agent.invoke({"messages" : [("user",f"Based on the following search results about {topic},"
    f"pick the most relavant url and scrape it for deeper content."
    f"search Results:\n{state['search_result'][:800]}")]})

    state['scraped_content'] = reader_agent_result['messages'][-1].content
    print("\n scraped content : ",state['scraped_content'])
    

    #step 3
    print("\n"+"="*50)
    print("writer agent is writing the report....")
    print("\n"+"="*50)

    reseach_combined=(
        f"SEARCH RESULTS:\n{state['search_result']}"
        f"\n\nDETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    state['final_report'] = writer_chain.invoke(
        {
            "topic" : topic,
            "research":reseach_combined
        }
    )
    print("\n"+"="*50)
    print("final_report : ",state['final_report'])
    print("\n"+"="*50)

    #step 4 -critics agent 
    print("\n"+"="*50)
    print("critics agent is reviewing the report...")
    print("\n"+"="*50)
    state['critique']=critic_chain.invoke({"report" : state['final_report']})
    print("\n"+"="*50)
    print("critique : ",state['critique'])
    print("\n"+"="*50)

    #step 5 - final output 
    print("\n"+"="*50)
    print("all process completed!")
    print("\n"+"="*50)

    return state


if __name__ == "__main__":
    topic = input(f"Enter topic for the research ")
    run_research_pipeline(topic)
    
    


    
