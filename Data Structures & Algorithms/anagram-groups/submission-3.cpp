class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<vector<string>> res;
        unordered_map<string, vector<string>> m;
        for (auto & str : strs){
            string key = str;
            sort(key.begin(), key.end());
            if (m.find(key) != m.end()){
                m[key].push_back(str);
            }else{
                m.insert({key, {str}});
            }
        }
        for (auto &[key, group] : m){
            res.push_back(group);
        }
        return res;
    }
};
