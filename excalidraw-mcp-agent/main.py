from builder import ExcalidrawBuilder

def main(): 
    builder = ExcalidrawBuilder()
    builder.add_rectangle(100,100,200,100)
    builder.add_text("Enter Password",116,137)
    builder.add_diamond(150,300,100,100)
    builder.add_text("Valid?" , 164,347)
    builder.add_ellipse(100,500,200,100)
    builder.add_text("Dashboard",146,557)
    builder.add_arrow(200, 200, 200, 300)
    builder.add_arrow(200, 420, 200, 520)
    builder.save("outputs/test.excalidraw")

if __name__ == "__main__":
    main()