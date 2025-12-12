# Emoji/icons untuk UI
class Icons:
    PLUS = "➕"
    TRENDING_UP = "📈"
    HISTORY = "📊"
    EDIT = "✏️"
    DELETE = "🗑️"
    REFRESH = "🔄"
    SAVE = "💾"
    CANCEL = "❌"
    CHECK = "✅"
    WARNING = "⚠️"
    CALENDAR = "📅"
    CLOCK = "🕐"
    MONEY = "💰"
    
    @staticmethod
    def get_icon(name):
        icons = {
            'plus': Icons.PLUS,
            'trending_up': Icons.TRENDING_UP,
            'history': Icons.HISTORY,
            'edit': Icons.EDIT,
            'delete': Icons.DELETE,
            'refresh': Icons.REFRESH,
            'save': Icons.SAVE,
            'cancel': Icons.CANCEL,
            'check': Icons.CHECK,
            'warning': Icons.WARNING,
            'calendar': Icons.CALENDAR,
            'clock': Icons.CLOCK,
            'money': Icons.MONEY
        }
        return icons.get(name, '')