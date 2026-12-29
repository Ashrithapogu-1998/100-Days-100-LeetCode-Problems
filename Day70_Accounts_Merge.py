class Solution:
    def accountsMerge(self, accounts):
        parent = list(range(len(accounts)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        email_map = {}

        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in email_map:
                    parent[find(i)] = find(email_map[email])
                else:
                    email_map[email] = i

        merged = {}

        for email, i in email_map.items():
            root = find(i)

            if root not in merged:
                merged[root] = []

            merged[root].append(email)

        result = []

        for root, emails in merged.items():
            name = accounts[root][0]
            result.append([name] + sorted(emails))

        return result
        
