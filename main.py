from fastmcp import FastMCP
import json
import random

#create the mcp instance
mcp=FastMCP("Simple Calculator Server")

@mcp.tool
def add(a:float,b:float)->float:

    """
    Add two number together

    Args:
        a:First Number
        b:second Number
    
    Returns:
        The sum of a and b
    
    """

    return a + b

#generate the random number

@mcp.tool
def generate_number(min_value:int=1,max_value:int=100)->int:
    """
    A random number generated from given min_val and max_val
    
    """
    return random.randint(min_value,max_value)

@mcp.resource("info://server")
def server_info()->str:
    """get the information about server""",
    info={
        "name":"Simple Calculator Server",
        "version":"1.0.0",
        "description":"A basic remote mcp server",
        "tools":['add number','generate_number'],
        "author":"Rahul kapade"
}
    
    return json.dumps(info,indent=2)


if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000) # remote mcp server
