#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;

constexpr int n=17, all=(1<<n)-1;
using Matrix=array<array<int,n>,n>;
using Layers=array<Matrix,n>;
struct Cost {
    Layers one{},two{};
    int weight(int i,int x,int y,int z) const {
        return one[i][x][y]+two[i][x][z];
    }
};

// In +8 order, distance one can force shk and distance two can force dk.
// All edge costs are nonnegative. Pay each edge when its last endpoint
// becomes available, including the three wraparound edges.
struct Search {
    const Cost& cost;
    int start;
    int path[n]={};
    int solution[n]={};
    int bound;
    long long seen=0;
    Search(const Cost& c,int root,int threshold):cost(c),start(root),bound(threshold+1){
        path[0]=root;
    }
    bool visit(int i,int remaining,int total){
        seen++;
        if(!remaining) {
            assert(i==n);
            bound=total;
            copy_n(path,n,solution);
            return true;
        }
        for(int choices=remaining;choices;choices&=choices-1){
            int x=__builtin_ctz(choices);
            int next=total+cost.one[i-1][path[i-1]][x];
            if(i>1)next+=cost.two[i-2][path[i-2]][x];
            if(i==n-2)next+=cost.two[i][x][start];
            if(i==n-1)next+=cost.weight(i,x,start,path[1]);
            if(next>=bound)continue;
            path[i]=x;
            if(visit(i+1,remaining^(1<<x),next))return true;
        }
        return false;
    }
    bool solve(){
        return visit(1,all^(1<<start),0);
    }
};

int main(int argc,char** argv){
    if(argc!=4)return 1;
    int begin=stoi(argv[1]),end=stoi(argv[2]),mode=stoi(argv[3]);
    int denominator,capacity;
    cin>>denominator>>capacity;
    string name;
    int id=-1;
    while(cin>>name){
        id++;
        Layers counts{};
        Matrix pooled{};
        int size=0;
        for(int t=0;t<(name=="within"?1:n);t++)
            for(int x=0;x<n;x++)for(int y=0;y<n;y++){
                int& z=counts[t][x][y];
                cin>>z;
                assert(cin&&z>=0);
                size+=z;
                pooled[x][y]+=z;
            }
        if(id<begin||id>=end||(mode&&name=="within"))continue;
        int root=0,highest=-1;
        for(int x=0;x<n;x++){
            int f=0;
            for(int y=0;y<n;y++)f+=pooled[x][y]+pooled[y][x];
            if(f>highest){root=x;highest=f;}
        }
        for(int speed:{12,13}){
            int scale=mode?1:n;
            int threshold=int(int64_t(capacity)*scale*size/denominator);
            Cost costs{};
            for(int s=0;s<n;s++)for(int x=0;x<n;x++)for(int y=0;y<n;y++){
                if(mode){
                    for(int t=0;t<n;t++){
                        int j=(s-speed*t+n*n)%n;
                        if(j+25-speed<n)costs.one[s][x][y]+=counts[t][x][y];
                        if(j-1-speed>=0)costs.two[s][x][y]+=counts[t][x][y];
                    }
                } else {
                    costs.one[s][x][y]=(speed-8)*pooled[x][y];
                    costs.two[s][x][y]=(16-speed)*pooled[x][y];
                }
            }
            long long visits=0;
            int passed=0;
            string witness="-";
            int best=-1;
            // The commonest letter anchors the cycle. Varying its residue
            // covers all rotations, including any starting phase.
            for(int base=0;base<(mode?n:1);base++){
                Cost cycle{};
                for(int i=0;i<n;i++){
                    int s=(base+i*8)%n;
                    cycle.one[i]=costs.one[s];
                    cycle.two[i]=costs.two[s];
                }
                Search search(cycle,root,threshold);
                if(search.solve()){
                    passed++;
                    if(best<0||search.bound<best) {
                        best=search.bound;
                        witness=string(n,'?');
                        for(int i=0;i<n;i++)
                            witness[(base+8*i)%n]=string("abcdefghilmnorstu")[search.solution[i]];
                    }
                }
                visits+=search.seen;
            }
            cout<<name<<' '<<speed<<' '<<size<<' '<<threshold<<' '<<passed<<' '<<best<<' '<<witness<<' '<<visits<<endl;
        }
    }
}
