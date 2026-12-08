// Route any legal stock selection to a connected target in at most 115 swaps.
static class Universal
{
    public static List<Move> Route(int[] pieces)
    {
        int[] path=Enumerable.Range(2,28).Concat(new[]{0,1}).Concat(Enumerable.Range(30,10)).ToArray();
        int[] desired=new int[40],position=Enumerable.Range(0,40).ToArray(),owner=new int[40];
        var bySize=position.GroupBy(i=>pieces[i]%3).ToDictionary(g=>g.Key,g=>g.ToArray());
        int offset=0;
        foreach(int color in path.Select(i=>pieces[i]/3).Distinct()) {
            int[] tiles=position.Where(i=>pieces[i]/3==color).ToArray();
            int[] goals=path.Skip(offset).Take(tiles.Length).ToArray();offset+=tiles.Length;
            var fixedTiles=tiles.Intersect(goals).ToHashSet();
            foreach(int i in fixedTiles) desired[i]=i;
            foreach(var (tile,goal) in tiles.Except(fixedTiles).Zip(goals.Except(fixedTiles))) desired[tile]=goal;
        }
        for(int i=0;i<40;++i) owner[desired[i]]=pieces[i]%3;
        var links=new Dictionary<(int,int),(int,int)>();
        foreach(var (a,group) in bySize) foreach(var (b,other) in bySize) {
            if(a>=b)continue;
            foreach(int i in group) {
                int j=Array.FindIndex(other,t=>pieces[t]/3==pieces[i]/3);
                if(j<0)continue;
                links[(a,b)]=(i,other[j]);links[(b,a)]=(other[j],i);break;
            }
        }
        var moves=new List<Move>();
        void Swap(int i,int j)
        {
            if(i==j)return;
            if(i<0 || j<0 || (pieces[i]/3!=pieces[j]/3 && pieces[i]%3!=pieces[j]%3))
                throw new InvalidDataException("Invalid universal-route transposition");
            moves.Add(new(position[i],position[j]));
            (position[i],position[j])=(position[j],position[i]);
        }
        void Stage(int i,int j)
        {
            var (left,right)=links[(pieces[i]%3,pieces[j]%3)];
            Swap(i,left);Swap(j,right);Swap(left,right);
        }
        int Flow(int a,int b) => bySize[a].FirstOrDefault(i=>owner[position[i]]==b,-1);
        int Wrong(int a) => bySize[a].FirstOrDefault(i=>owner[position[i]]!=a,-1);
        int[] sizes=bySize.Keys.ToArray();
        if(links.Count==sizes.Length*(sizes.Length-1)) {
            foreach(int a in sizes) foreach(int b in sizes) {
                if(a>=b)continue;
                while(Flow(a,b)>=0 && Flow(b,a)>=0) Stage(Flow(a,b),Flow(b,a));
            }
            if(sizes.Length==3) {
                int a=sizes[0],b=sizes[1],c=sizes[2];
                if(Flow(a,b)<0)(b,c)=(c,b);
                while(Flow(a,b)>=0) {Stage(Flow(a,b),Flow(b,c));Stage(Flow(a,c),Flow(c,a));}
            }
        } else {
            int center=sizes.Single(s=>sizes.Count(o=>links.ContainsKey((s,o)))==2);
            int[] ends=sizes.Where(s=>s!=center).ToArray();
            while(Wrong(center)>=0) {
                int i=Wrong(center);
                Stage(i,Wrong(owner[position[i]]));
            }
            if(Wrong(ends[0])>=0) {
                Stage(Wrong(ends[0]),bySize[center][0]);
                while(Wrong(center)>=0) {
                    int i=Wrong(center),end=owner[position[i]],other=end==ends[0]?ends[1]:ends[0];
                    int j=Flow(end,other);if(j<0)j=Flow(end,center);
                    Stage(i,j);
                }
            }
        }
        foreach(var (size,tiles) in bySize) {
            if(tiles.Any(i=>owner[position[i]]!=size)) throw new InvalidDataException("Misclassified entry");
            foreach(int i in tiles.SkipLast(1)) if(position[i]!=desired[i])
                Swap(i,tiles.Single(j=>position[j]==desired[i]));
        }
        if(!position.SequenceEqual(desired) || moves.Count>115) throw new InvalidDataException("Failed universal bound");
        return moves;
    }
}
