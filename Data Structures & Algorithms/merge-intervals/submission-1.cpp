class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(),[](vector<int> a, vector<int> b){ return a[0] < b[0];});

        vector<vector<int>> res;
        for (auto & intv : intervals){
            if(res.empty() || res.back()[1] < intv[0]){
                res.push_back(intv);
            }else{
                res.back()[1] = max(res.back()[1], intv[1]);
            }
        }
        return res;
    }
};
