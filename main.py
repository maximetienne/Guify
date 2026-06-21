from imgui_bundle import imgui, immapp

def gui():
    imgui.text("Hello!")

immapp.run(gui, window_title="Mon App", window_size=(800, 600))