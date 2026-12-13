class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int,int> counter;
        for (int num : nums){
            counter[num] ++;
        }
        priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int, int>>> heap;
        for (auto &[num, freq] : counter){
            heap.push({freq, num});
            if (heap.size() > k) heap.pop();
        }
        vector<int> res;
        while(!heap.empty()){
            res.push_back(heap.top().second);
            heap.pop();
        }
        return res;
    }
};
