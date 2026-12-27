/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int kthSmallest(TreeNode* root, int k) {
        int res = -1;
        recHelper(root, k, res);
        return res;
    }

    void recHelper(TreeNode* root, int& k, int& res){
        if(root == nullptr || k < 0) return;
        
        recHelper(root->left, k, res);
        k -= 1;
        if(k == 0) {
            res = root->val;
            return;
        }
        recHelper(root->right, k, res);
    }
};
