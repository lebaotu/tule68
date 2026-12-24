makeLesson("S461", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "In",
        5
      ],
      [
        "set",
        "Hôm",
        5
      ],
      [
        "say",
        "Đặt vé"
      ]
    ],
    [
      2,
      [
        "click"
      ],
      [
        "send",
        "So"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "say",
        "Chưa đặt"
      ]
    ],
    [
      0,
      [
        "receive",
        "So"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "In"
          ],
          [
            "var",
            "Hôm"
          ]
        ],
        [
          [
            "send",
            "Mở"
          ]
        ],
        [
          [
            "say",
            "Vào ngày 5"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Mở"
      ],
      [
        "say",
        "Hợp lệ"
      ]
    ]
  ],
  "vars": [
    "In",
    "Hôm"
  ],
  "lists": {},
  "hiddenVars": [],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Hôm",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "In": 5,
    "Hôm": 5,
    "say": "Hợp lệ",
    "x": -40,
    "startX": -40,
    "other": 70
  },
  "hint": "Lệch một ngày:Đổi ngày tham quan từ 5 thành 6.",
  "positions": [
    [
      -40,
      0
    ],
    [
      70,
      20
    ],
    [
      -120,
      30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    40
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "gesture",
    "target": 0,
    "taps": 1,
    "guide": "Bấm Vé A để đặt vé trước cổng. Ngày in trùng ngày tham quan thì khóa báo hợp lệ. Bấm Bạn nhỏ khi chưa đặt thì được nhắc. Mức 1 hết khối nên vé không kéo tự do và khóa không trượt.",
    "call": "In dấu hợp lệ hoặc nhắc ngày được vào",
    "alt": 4,
    "gestures": [
      {
        "kind": "clicks",
        "steps": [
          {
            "actor": 2
          }
        ],
        "expect": {
          "In": 5,
          "Hôm": 5,
          "say": "Hợp lệ",
          "x": -40,
          "startX": -40,
          "other": 70
        }
      },
      {
        "kind": "clicks",
        "steps": [
          {
            "actor": 0
          }
        ],
        "expect": {
          "In": 5,
          "Hôm": 5,
          "say": "Chưa đặt",
          "x": -40,
          "startX": -40,
          "other": 70
        }
      }
    ]
  }
});
