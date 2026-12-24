makeLesson("S062", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Chữ",
        0
      ],
      [
        "say",
        "Mở sách"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Đọc"
      ]
    ],
    [
      0,
      [
        "receive",
        "Đọc"
      ],
      [
        "set",
        "Chữ",
        1
      ],
      [
        "set",
        "Chữ",
        2
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Chữ"
          ],
          2
        ],
        [
          [
            "send",
            "Đủ"
          ]
        ],
        [
          [
            "say",
            "Thiếu"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Đủ"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        "Tựa"
      ]
    ]
  ],
  "vars": [
    "Chữ"
  ],
  "lists": {},
  "hiddenVars": [],
  "bugs": [
    {
      "path": [
        2,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Chữ",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Chữ": 2,
    "say": "Tựa",
    "x": -40,
    "startX": -40
  },
  "hint": "Thiếu một chữ:Đổi lần gán chữ thứ hai từ 2 thành 1.",
  "positions": [
    [
      -40,
      10
    ],
    [
      50,
      20
    ],
    [
      0,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    45
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Cú. Mở sách và hiện chữ từ trái qua phải. Đủ hai chữ thì Cú đọc tựa.",
    "call": "Cú đọc tựa khi đủ chữ",
    "alt": 4
  }
});
