    import requests   
    import time



    SERVER = "http://127.0.0.1:3080"
    AUTH = ("admin", "YOUR_PASSWORD")
    PROJECT_NAME = "OSPF Routing protocol"


    def get_json(url):
        return requests.get(url, auth=AUTH).json()



    def post_json(url, payload):
        return requests.post(url, json=payload, auth=AUTH).json()

    # Templates
    templates = get_json(f"{SERVER}/v2/templates")
    print(templates) 
    find = lambda name: next(t for t in templates if name.lower() in t["name"].lower())

    router_tpl = find("c7200")
    switch_tpl = find("ethernet switch")
    pc_tpl = find("vpcs")

    image_name = router_tpl.get("image", "c7200-advipservicesk9-mz.152-4.S5.image")


    # Project
    projects = get_json(f"{SERVER}/v2/projects")
    existing = next((p for p in projects if p["name"].strip().lower() == PROJECT_NAME.lower()), None)
    PROJECT_ID = existing["project_id"] if existing else post_json(f"{SERVER}/v2/projects", {"name": PROJECT_NAME})["project_id"]

    post_json(f"{SERVER}/v2/projects/{PROJECT_ID}/open", {})


    # Node creation
    def create_router(name, x, y):
        return post_json(f"{SERVER}/v2/projects/{PROJECT_ID}/nodes", {
            "name": name,
            "template_id": router_tpl["template_id"],
            "node_type": "dynamips",
            "compute_id": "local",
            "symbol": router_tpl.get("symbol"),
            "properties": {
                "platform": "c7200",
                "image": image_name,
                "ram": 512,

                # Built-in FastEthernet0/0
                # Adds FastEthernet1/0 and FastEthernet1/1
                "slot1": "PA-2FE-TX"
            },
            "x": x,
            "y": y
        })


    def create_switch(name, x, y):
        return post_json(f"{SERVER}/v2/projects/{PROJECT_ID}/nodes", {
            "name": name,
            "template_id": switch_tpl["template_id"],
            "node_type": switch_tpl["template_type"],
            "compute_id": "local",
            "symbol": switch_tpl.get("symbol"),
            "x": x, "y": y
        })


    def create_pc(name, x, y):
        return post_json(f"{SERVER}/v2/projects/{PROJECT_ID}/nodes", {
            "name": name,
            "template_id": pc_tpl["template_id"],
            "node_type": pc_tpl["template_type"],
            "compute_id": "local",
            "symbol": pc_tpl.get("symbol"),
            "x": x, "y": y
        })

    def add_label(text, x, y):
        requests.post(
            f"{SERVER}/v2/projects/{PROJECT_ID}/drawings",
            json={
                "x": x,
                "y": y,
                "z": 0,
                "svg": f"""
                <svg width="180" height="25">
                <text x="0" y="18"
                        font-size="14"
                        fill="#000000">{text}</text>
                </svg>
                """
            },
            auth=AUTH
        )

    # Build topology
    # R1 and R4 sit on the edges (y=0), R2 and R3 are transit routers
    # offset in y so the OSPF backbone path is visually distinct
    r1 = create_router("R1", -300, 0)
    r2 = create_router("R2", 150, -130)
    r3 = create_router("R3", 150, 130)
    r4 = create_router("R4", 600, 0)

    sw1 = create_switch("SW1", -300, 200)
    sw4 = create_switch("SW4", 600, 200)

    pc1 = create_pc("PC1", -400, 400)
    pc2 = create_pc("PC2", -200, 400)
    pc7 = create_pc("PC7", 500, 400)
    pc8 = create_pc("PC8", 700, 400)

    add_label("10.0.12.0/30", -100, -80)
    add_label("10.0.13.0/30", -100, 80)
    add_label("10.0.24.0/30", 400, -80)
    add_label("10.0.34.0/30", 400, 80)

    # Links
    def link(a, ap, b, bp, a_adapter=0, b_adapter=0):
        response = post_json(
            f"{SERVER}/v2/projects/{PROJECT_ID}/links",
            {
                "nodes": [
                    {
                        "node_id": a,
                        "adapter_number": a_adapter,
                        "port_number": ap
                    },
                    {
                        "node_id": b,
                        "adapter_number": b_adapter,
                        "port_number": bp
                    }
                ]
            }
        )

        return response


    # ============================
    # Router <-> Switch connections
    # ============================

    # R1 LAN
    link(
        r1["node_id"], 0,
        sw1["node_id"], 0
    )

    # R4 LAN
    link( r4["node_id"], 0, sw4["node_id"], 0 )

    # R1 Fa1/0 ---- R2 Fa1/0
    link( r1["node_id"], 0, r2["node_id"], 0, a_adapter=1, b_adapter=1)

    # R1 Fa1/1 ---- R3 Fa1/0
    link( r1["node_id"], 1, r3["node_id"], 0, a_adapter=1, b_adapter=1)

    # R4 Fa1/0 ---- R2 Fa1/1
    link( r4["node_id"], 0, r2["node_id"], 1, a_adapter=1, b_adapter=1)

    # R4 Fa1/1 ---- R3 Fa1/1
    link( r4["node_id"], 1, r3["node_id"], 1, a_adapter=1, b_adapter=1 )

    link(sw1["node_id"], 1, pc1["node_id"], 0)
    link(sw1["node_id"], 2, pc2["node_id"], 0)
    link(sw4["node_id"], 1, pc7["node_id"], 0)
    link(sw4["node_id"], 2, pc8["node_id"], 0)
    print("All links created successfully.")

    print("Topology built.")

    print("Starting all nodes...")

    # Get all nodes in the project
    nodes = get_json(f"{SERVER}/v2/projects/{PROJECT_ID}/nodes")

    # Start each node
    for node in nodes:
        node_id = node["node_id"]
        name = node["name"]

        response = requests.post(
            f"{SERVER}/v2/projects/{PROJECT_ID}/nodes/{node_id}/start",
            auth=AUTH
        )

        if response.status_code in (200, 201):
            print(f"Started {name}")
        else:
            print(f"Failed to start {name}: {response.status_code}")

    # Give the devices time to boot
    print("Waiting for devices to boot...")
    time.sleep(30)

    print("All machines should now be running.")