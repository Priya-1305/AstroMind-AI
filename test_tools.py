from tools.iss_tool import iss_tool
from tools.nasa_tool import nasa_tool
from tools.launch_tool import launch_tool

print("ISS")
print(iss_tool.invoke({}))

print()

print("NASA")
print(nasa_tool.invoke({}))

print()

print("Launch")
print(launch_tool.invoke({}))