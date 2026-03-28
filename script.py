import edge_tts
import inspect

with open("out.txt", "w") as f:
    f.write(str(dir(edge_tts)))
    if hasattr(edge_tts, "Communicate"):
        f.write("\nCommunicate init: ")
        f.write(str(inspect.signature(edge_tts.Communicate.__init__)))
