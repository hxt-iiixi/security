import json

class RBACSystem:
    def __init__(self, policy_file='rbac_policy.json'):
        self.policy_file = policy_file
        self.roles = self._load_roles()
        self.users = {}

    def _load_roles(self):
        """Load roles and permissions from policy file"""
        default_roles = {
            'guest': ['read_public'],
            'user': ['read_public', 'write_own', 'read_own'],
            'editor': ['read_public', 'write_own', 'read_own', 'edit_public'],
            'admin': [
                'read_public', 'write_own', 'read_own',
                'edit_public', 'delete_any', 'manage_users'
            ]
        }

        # Try to load from file, use defaults if file not found / invalid
        try:
            with open(self.policy_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, dict) and data:
                    return data
                return default_roles
        except FileNotFoundError:
            return default_roles
        except json.JSONDecodeError:
            return default_roles

    def add_user(self, user_id, role='user'):
        """Add a user with specified role"""
        if role not in self.roles:
            raise ValueError(f"Invalid role: {role}")
        self.users[user_id] = role

    def check_permission(self, user_id, permission):
        """Check if user has specific permission"""
        role = self.users.get(user_id)
        if not role:
            return False
        return permission in self.roles.get(role, [])

    def can_access_file(self, user_id, filename, action='read'):
        """Check if user can perform action on file"""
        file_permissions = {
            'public.txt': {'read': 'read_public', 'write': 'edit_public'},
            f'{user_id}_private.txt': {'read': 'read_own', 'write': 'write_own'},
            'admin_logs.txt': {'read': 'delete_any', 'write': 'manage_users'}
        }

        perms = file_permissions.get(filename)
        if not perms:
            return False

        required_permission = perms.get(action)
        if not required_permission:
            return False

        return self.check_permission(user_id, required_permission)

    def list_users(self):
        """List all users and their roles"""
        if not self.users:
            return "No users found."
        return "\n".join([f"{user_id}: {role}" for user_id, role in self.users.items()])


# Sample data (optional)
sample_users = [
    ('guest1', 'guest'),
    ('user1', 'user'),
    ('editor1', 'editor'),
    ('admin1', 'admin')
]
