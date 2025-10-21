import random
import math
import networkx as nx
import matplotlib.pyplot as plt

nokta_sayisi = 10
noktalar = {i: (random.random(), random.random()) for i in range(nokta_sayisi)}

graf = nx.complete_graph(nokta_sayisi)
for i, j in graf.edges():
    xi, yi = noktalar[i]
    xj, yj = noktalar[j]
    graf[i][j]['weight'] = math.hypot(xi - xj, yi - yj)

baslangic = 0
ziyaret_edilmemis = set(graf.nodes())
tur = [baslangic]
ziyaret_edilmemis.remove(baslangic)
mevcut = baslangic

while ziyaret_edilmemis:
    en_yakin = min(ziyaret_edilmemis, key=lambda x: graf[mevcut][x]['weight'])
    tur.append(en_yakin)
    ziyaret_edilmemis.remove(en_yakin)
    mevcut = en_yakin

tur.append(baslangic)

toplam_maliyet = 0
for i in range(len(tur)-1):
    toplam_maliyet += graf[tur[i]][tur[i+1]]['weight']

print("Tur sırası:", " -> ".join(map(str, tur)))
print(f"Toplam maliyet: {toplam_maliyet:.4f}")

fig, ax = plt.subplots(figsize=(10, 8))
pozisyon = noktalar

ax.set_title(f"En Yakın Komşu Algoritması \nToplam Maliyet: {toplam_maliyet:.4f}", 
             fontsize=13, fontweight='bold')

nx.draw_networkx_edges(graf, pozisyon, alpha=0.15, ax=ax, edge_color='gray', width=0.5)

tur_kenarlari = []
for i in range(len(tur)-1):
    tur_kenarlari.append((tur[i], tur[i+1]))

nx.draw_networkx_edges(graf, pozisyon, edgelist=tur_kenarlari, width=2.5, 
                       edge_color='#2E86AB', ax=ax, arrows=True, 
                       arrowsize=18, arrowstyle='->', connectionstyle='arc3,rad=0.08')

nx.draw_networkx_nodes(graf, pozisyon, node_color='#A7C4D0', 
                       node_size=600, ax=ax, edgecolors='black', linewidths=1.5)

nx.draw_networkx_nodes(graf, pozisyon, nodelist=[baslangic], 
                       node_color='#E63946', node_size=800, ax=ax, 
                       edgecolors='darkred', linewidths=2)

nx.draw_networkx_labels(graf, pozisyon, font_size=11, font_weight='bold', ax=ax)

for idx, dugum in enumerate(tur[:-1]):
    x, y = noktalar[dugum]
    ax.text(x, y-0.075, f"{idx+1}", fontsize=8, ha='center', 
            bbox=dict(boxstyle='round,pad=0.25', facecolor='#FFE66D', alpha=0.8))

plt.tight_layout()
plt.savefig('tsp.png', dpi=250)
plt.show()