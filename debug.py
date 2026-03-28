import inspect
import edge_tts

with open("output_debug.txt", "w") as f:
    try:
        f.write(str(inspect.signature(edge_tts.Communicate.__init__)))
    except Exception as e:
        f.write("Error: " + str(e))
