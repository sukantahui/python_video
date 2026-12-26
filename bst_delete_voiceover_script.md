# Voiceover Script: BST Deletion (Node With Two Subtrees Having Children)

**Voice:** AI Awaaz — `Sukanta English v3` (`AIA-NZ54-BTS3-VZW5`, `v2`, `en-IN`)  
**Topic:** Deleting a Binary Search Tree node (`50`) whose left (`30`) and right (`70`) children also have children and grandchildren.  
**Total Spoken Runtime:** ~2 min 05 sec (`120.33s` speech + transitions)  
**Video File:** `bst_delete.py` (`BSTDeleteTwoChildren`)

---

| Time | Segment | Visual Cue | Voiceover Script |
| --- | --- | --- | --- |
| `0:00` | `seg_01_intro` (`14.04s`) | Title fades in; 12-node BST draws (`50` at root with left/right subtrees and grandchildren). | *"Welcome to Coder and AccoTax. Today we will learn how to delete a node from a Binary Search Tree when that node has two children, and those children also have their own subtrees."* |
| `0:14` | `seg_02_target` (`25.06s`) | Node `50` highlights in red; left subtree (`30..35`) highlights teal, right subtree (`70..90`) highlights purple; BST rule banner appears at bottom. | *"Suppose we want to delete node 50. Notice that 50 has a left subtree rooted at 30 and a right subtree rooted at 70, each with children and grandchildren. We cannot simply remove 50, because every value on the left must stay smaller than the root, and every value on the right must stay larger."* |
| `0:40` | `seg_03_rule` (`20.30s`) | Golden pointer starts on `50`, moves right to `70`, then left to `60`; `60` highlights in gold. | *"Here is the deletion rule for two children: replace the node with its Inorder Successor, the smallest value in its right subtree. To find it, step right once to 70, then move as far left as possible until reaching 60."* |
| `1:01` | `seg_04_child65` (`14.28s`) | Bottom rule highlights `60`'s right child `65` in cyan. | *"Notice that 60 has no left child, making it the smallest value greater than 50. However, 60 still has a right child, 65, which we must keep attached to the tree."* |
| `1:16` | `seg_05_copy` (`15.46s`) | Label `60` glides up into `50`'s circle; root turns green; subtrees briefly confirm `< 60 <`. | *"First, copy the successor value, 60, into the target node. Because 60 is greater than everything in the left subtree and smaller than everything else on the right, the Binary Search Tree property holds."* |
| `1:32` | `seg_06_relink` (`9.72s`) | Old `60` node fades out; `65` moves up to become `70.left` with an updated edge. | *"Next, delete the old node 60, and promote its right child 65 up to become the new left child of 70."* |
| `1:42` | `seg_07_verify` (`21.48s`) | `Inorder: 10, 20, 25, 30, 35, 40, 60, 65, 70, 80, 90` appears at bottom while each node pulses in sorted order. | *"Finally, check the inorder traversal: 10, 20, 25, 30, 35, 40, 60, 65, 70, 80, and 90. Every value is strictly sorted, confirming the Binary Search Tree is valid. Thanks for watching!"* |
