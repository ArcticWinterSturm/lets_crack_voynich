#define LEAF_LIBRARY
#include "leaf_joint.cpp"

// Use actual spokes relative to ring 3. Fix the rotation at the first
// prescribed letter. Record every possible input for the other block.
struct PairSearch:Test {
    string w[2];
    int known;
    Input key;
    Inputs result;
    void go(int u,int a,int block,size_t at,size_t j,int rotation,Input& free) {
        if(block==2){
            if(!ends(u,"q"))return;
            Input letters=free;
            // A dash asks for a free neighbour. Normalize to the first
            // letter of the target block in this case.
            if(key.empty())rotation=(17-letters.front())%17;
            for(int& t:letters)t=(t+rotation)%17;
            result.insert(letters);
            return;
        }
        if(at==w[block].size()){
            if(key.empty()||block!=known||j==key.size())go(u,a,block+1,0,0,rotation,free);
            return;
        }
        if(block==known&&!key.empty()&&j==key.size())return;
        auto& row=graph[u];
        int c=w[block][at];
        for(int p=row.lo[c];p<row.lo[c+1];p++){
            auto& e=row.edges[p];
            if(w[block].compare(at,e.word.size(),e.word))continue;
            int r=rotation,t=(a+e.p)%17;
            if(block==known){
                if(!key.empty()&&j==0)r=(key[0]-t+17)%17;
                if(!key.empty()&&(t+r)%17!=key[j])continue;
            }else free.push_back(t);
            go(dest(e),(a+e.origin)%17,block,at+e.word.size(),j+1,r,free);
            if(block!=known)free.pop_back();
        }
    }
};
int main(int argc,char** argv){
    prepare();
    PairSearch s;
    s.shift[0]=argc>1?stoi(argv[1]):13;
    s.shift[1]=32;
    for(int b=0;b<68;b++){
        s.states.push_back(b*68+s.shift[0]);
        s.states.push_back(b*68+(b+32)%68);
    }
    string k;
    while(cin>>s.w[0]>>s.w[1]>>s.known>>k){
        s.key.clear();
        if(k!="-")for(char c:k)s.key.push_back(c-'A');
        s.result.clear();
        Input path;
        for(int u:s.states)s.go(u,0,0,0,0,-1,path);
        for(auto& row:s.result){
            for(int t:row)cout<<char('A'+t);
            cout<<' ';
        }
        cout<<'\n';
    }
}
