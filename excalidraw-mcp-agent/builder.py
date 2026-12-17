import json
import uuid
import random
import time

class ExcalidrawBuilder: 

    def __init__(self): 
        self.elements = []
        
    def generate_id(self): 
        return uuid.uuid4().hex

    def save(self,filename): 
        diagram = { 
            "type" : "excalidraw", 
            "version" : 2,
            "source" : "https://excalidraw.com",
            "elements": self.elements,
            "appState": {
                "viewBackgroundColor": "#ffffff"
            },
            "files": {}
        }

        with open(filename,"w",encoding="utf-8") as file: 
            json.dump(diagram,file,indent=4)
        print(f"Created {filename}")

    def create_element(self,element_type,x,y,width,height):
        return {
            "id": self.generate_id(),
            "type": element_type,
            "x": x,
            "y": y,
            "width": width,
            "height": height,
            "angle": 0,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "index": None,
            "roundness": None,
            "seed": random.randint(1, 2147483647),
            "version": 1,
            "versionNonce": random.randint(1, 2147483647),
            "isDeleted": False,
            "boundElements": [],
            "updated": int(time.time() * 1000),
            "link": None,
            "locked": False
        }

    def add_rectangle(self,x,y,width,height): 
       element = self.create_element(
           "rectangle",x,y,width,height
       )
       self.elements.append(element)
       return element["id"]

    def add_diamond(self,x,y,width,height): 
        element = self.create_element(
            "diamond",x,y,width,height
        )
        self.elements.append(element)
        return element["id"]

    def add_ellipse(self,x,y,width,height): 
        element=self.create_element(
            "ellipse",x,y,width,height
        ) 
        self.elements.append(element)
        return element["id"]

    def add_text(self,text,x,y,font_size=20): 

        width=len(text)*font_size*0.6
        height = font_size * 1.25
        element = self.create_element(
            "text",x,y,width,height
        )

        element.update({
            "text":text,
            "originalText":text,
            "fontSize":font_size,
            "fontFamily":1,
            "textAlign":"center",
            "verticalAlign" : "middle",
            "containerId" : None,
            "autoResize": True,
            "lineHeight" : 1.25
        })

        self.elements.append(element)

        return element["id"]

    def add_arrow(self,x1,y1,x2,y2): 
        dx = x2 - x1
        dy = y2 - y1
        element = self.create_element(
            "arrow",x1,y1,abs(dx),abs(dy)
        )

        element.update({
            "points": [
                [0,0],
                [dx,dy]
            ], 
            "startBinding": None,
            "endBinding": None, 
            "startArrowhead": None,
            "endArrowhead": "arrow",
            "lastCommittedPoint":None,
            "elbowed":False
        })

        self.elements.append(element)
        return element["id"]
