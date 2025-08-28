import asyncio
from agents import Agent,Runner,trace,RunContextWrapper
from dotenv import load_dotenv
from connection import config
from pydantic import BaseModel
load_dotenv()

#####example of dynamic intruction
##### create the class context
class PersonInfo(BaseModel):
    user_name:str
    user_info:str
#### create instance of the class
personOne= PersonInfo(
    user_name="samia",
    user_info="A teacher"
)
### create the function of dynamic instruction
async def my_dynamic_intructions(ctx:RunContextWrapper[PersonInfo],agent:Agent):
    if ctx.context.user_info == "A full stack developer" or ctx.context.user_info == "A data scientist":
        return"""
        Keep your answers simple and easy to understand."""
    elif ctx.context.user_info == "A teacher":
        return"""
        Use analogies and examples to explain concepts."""  
    #### create agent
personAgent= Agent(
    name="personAgent",
    instructions=my_dynamic_intructions
)
    ### run the agent
async def main():
    with trace("dynamic intruction..."):
        result = await Runner.run(personAgent,"what is python?",run_config=config,context=personOne)
        print(result.final_output)
#### run the main execution file
if __name__ == "__main__":
    asyncio.run(main())