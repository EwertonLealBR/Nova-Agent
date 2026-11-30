BROWSER_NAVIGATE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_navigate",
        "description": (
            "Open a URL in Nova's browser. "
            "Use this when you need to visit a website."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The URL to open.",
                }
            },
            "required": ["url"],
        },
    },
}


BROWSER_OBSERVE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_observe",
        "description": (
            "Inspect the current browser page. "
            "Returns the page title, URL, visible text, "
            "and interactive elements with references. "
            "Call this before interacting with a page."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
}


BROWSER_CLICK_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_click",
        "description": (
            "Click an interactive browser element using "
            "a reference returned by browser_observe."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "element_ref": {
                    "type": "string",
                    "description": (
                        "Element reference returned by "
                        "browser_observe, such as '3'."
                    ),
                }
            },
            "required": ["element_ref"],
        },
    },
}


BROWSER_TYPE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_type",
        "description": (
            "Enter text into an input or textbox using "
            "a reference returned by browser_observe."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "element_ref": {
                    "type": "string",
                },
                "text": {
                    "type": "string",
                },
            },
            "required": [
                "element_ref",
                "text",
            ],
        },
    },
}


BROWSER_PRESS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_press",
        "description": (
            "Press a keyboard key in the browser, "
            "such as Enter, Escape, Tab, ArrowDown, etc."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "key": {
                    "type": "string",
                }
            },
            "required": ["key"],
        },
    },
}


BROWSER_SCROLL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_scroll",
        "description": (
            "Scroll the current browser page up or down."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "direction": {
                    "type": "string",
                    "enum": [
                        "up",
                        "down",
                    ],
                },
                "amount": {
                    "type": "integer",
                    "description": "Scroll distance in pixels.",
                },
            },
            "required": ["direction"],
        },
    },
}


BROWSER_BACK_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_back",
        "description": "Navigate back in browser history.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
}


BROWSER_FORWARD_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_forward",
        "description": "Navigate forward in browser history.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
}


BROWSER_CLOSE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "browser_close",
        "description": "Close Nova's browser.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
}