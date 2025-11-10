INF=10**9

def prim(matrix, n):
    visited=[False]*n       #it is for edges cost keys visited
    key=[INF]*n
    mst_parent=[-1]*n

    key[0]=0

  
    #this for loop is for Edges Cost Key
    for _ in range(n-1):
        selected_node=-1
        for i in range(n): 
            if visited[i]==False and (selected_node==-1 or key[i]<key[selected_node]):
                selected_node=i
        
        visited[selected_node]=True

        #this for loop is for Neighbors

        for v in range(n):                    #if current cost lesser than the one in stored
         if matrix[selected_node][v]!=0 and not visited[v] and matrix[selected_node][v]<key[v]:
          key[v]=matrix[selected_node][v]
          mst_parent[v]=matrix[selected_node]

    return mst_parent, key

def main():
    n=int(input("No. of locations"))
    matrix=[[0]*n for _ in range(n)]
    edge = int(input("No of connections"))
    print(" Enter each connection u, v, time")
    for _ in range(edge):
       line=input().split()
       u=int(line[0])
       v=int(line[1])
       w=int(line[2])

       matrix[u][v]=w
       matrix[v][u]=w

    parent, key=prim(matrix, n)
    total=0
    for i in range(1, n):
       print(parent[i], "-",key[i], " ",i)
       total+=key[i]
    print("MST TIME:",total)

main()




