from agent import build_reader_agent,build_search_agent,writer_chain,critic_chain

def run_research_pipeline(topic: str) -> dict:

  state = {}

  #search agent working
  print("\n"+"="*50)
  print("step1 - search agent is working...")
  print("+"*50)

  search_agent = build_search_agent()
  search_res = search_agent.invoke({
    "messages":[("user",f"Find recent, reliable and detailed information about: {topic}"
    )]
  })
  state["search_results"] = search_res['messages'][-1].content

  print("\n Search result",state['search_results'])



  # step-2 reader agent
  print("\n"+"="*50)
  print("step2 - Reader agent is scraping...")
  print("+"*50)

  reader_agent = build_reader_agent()
  reader_res = reader_agent.invoke({
    "messages": [(
        "user",
        f"Based on the following search results about '{topic}', "
        f"pick the most relevant URL and scrape it for deeper content.\n\n"
        f"Search Results:\n{state['search_results'][:800]}"
    )]
  })
  
  state['scraped_content'] = reader_res['messages'][-1].content

  print("\nScraped Content\n", state['scraped_content'])


  # setp3 --> writer chain

  print("\n"+"="*50)
  print("step3 - Writer is drafting...")
  print("+"*50)

  research_combined = (
    f"SEARCH RESULTS: \n {state['search_results']} \n\n"
    f"DETAILED SCRAPED CONTENT; \n {state['scraped_content']}"
  )

  state['report'] = writer_chain.invoke({
    "topic": topic,
    "research": research_combined
  })

  print("\nFinal Report\n", state['report'])


  # step4 - critic report
  print("\n"+"="*50)
  print("step4 - Critic is reviewing...")
  print("+"*50)

  state['feedback'] = critic_chain.invoke({
    "report" : state['report']
  })

  print("\nCritic Report \n", state['feedback'])

  return state


if __name__ == "__main__":
  topic = input("\n Enter the topic: ")
  run_research_pipeline(topic)
