import sqlite3
import json
import networkx as nx
import matplotlib.pyplot as plt

DB_PATH = "storage/orchestrator.db"


def fetch_results():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT tool, target, result FROM results")
    rows = cursor.fetchall()

    conn.close()
    return rows


def build_attack_graph(rows):

    G = nx.DiGraph()

    for tool, target, result_json in rows:

        try:
            result = json.loads(result_json)
        except:
            continue

        host_node = f"Host\n{target}"
        G.add_node(host_node, type="host")

        # Handle Nmap results
        if tool.lower() == "nmap" and result.get("success"):

            ports = result.get("open_ports", [])
            services = result.get("services", [])

            for port, service in zip(ports, services):

                service_node = f"{service.upper()}\nPort {port}"

                G.add_node(service_node, type="service")

                G.add_edge(host_node, service_node)

        # Handle Metasploit results
        if tool.lower() == "metasploit" and result.get("success"):

            exploit = result.get("exploit", "Exploit")

            exploit_node = f"Exploit\n{exploit}"

            G.add_node(exploit_node, type="exploit")

            G.add_edge(host_node, exploit_node)

    return G


def draw_graph(G):

    pos = nx.spring_layout(G, seed=42, k=0.8)

    host_nodes = [n for n, d in G.nodes(data=True) if d["type"] == "host"]

    service_nodes = [n for n, d in G.nodes(data=True) if d["type"] == "service"]
    
    exploit_nodes = [n for n, d in G.nodes(data=True) if d["type"] == "exploit"]

    plt.figure(figsize=(12,8))

    nx.draw_networkx_nodes(
        G, pos,
        nodelist=host_nodes,
        node_color="#6fa8dc",
        node_size=2500,
        label="Host"
    )

    nx.draw_networkx_nodes(
        G, pos,
        nodelist=service_nodes,
        node_color="#f6b26b",
        node_size=2200,
        label="Service"
    )

    nx.draw_networkx_nodes(
        G, pos,
        nodelist=exploit_nodes,
        node_color="#e06666",
        node_size=2200,
        label="Exploit"
    )

    nx.draw_networkx_edges(
        G, pos,
        edge_color="gray",
        arrows=True,
        width=2
    )

    nx.draw_networkx_labels(
        G, pos,
        font_size=10,
        font_weight="bold"
    )

    plt.title(
        "Attack Graph Generated from Automated Red-Team Orchestrator",
        fontsize=14
    )

    # Legend moved outside graph
    plt.legend(
        scatterpoints=1,
        loc="upper left",
        bbox_to_anchor=(1,1)
    )

    plt.axis("off")

    plt.tight_layout()

    # Save images
    plt.savefig("attack_graph.png", dpi=300, bbox_inches="tight")
    plt.savefig("attack_graph.svg", bbox_inches="tight")

    plt.show()


def main():

    rows = fetch_results()

    if not rows:
        print("No results found in database")
        return

    G = build_attack_graph(rows)

    print("Nodes:", G.number_of_nodes())
    print("Edges:", G.number_of_edges())

    draw_graph(G)


if __name__ == "__main__":
    main()