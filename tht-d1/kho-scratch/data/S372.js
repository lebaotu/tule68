makeLesson("S372", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "A",
        3
      ],
      [
        "set",
        "B",
        4
      ],
      [
        "set",
        "Rộng",
        2
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Chạm hoa"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "So"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "So"
      ],
      [
        "set",
        "Lệch",
        [
          "math",
          "abs",
          [
            "-",
            [
              "var",
              "A"
            ],
            [
              "var",
              "B"
            ]
          ]
        ]
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Lệch"
          ],
          [
            "var",
            "Rộng"
          ]
        ],
        [
          [
            "send",
            "Nở"
          ],
          [
            "say",
            "Hạt"
          ]
        ],
        [
          [
            "say",
            "Lệch"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Nở"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "A",
    "B",
    "Rộng",
    "Lệch"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        4
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "B",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "A": 3,
    "B": 4,
    "Rộng": 2,
    "Lệch": 1,
    "say": "Hạt",
    "x": -40,
    "startX": -40
  },
  "hint": "Đổi bông sau:Đổi lúc nở của bông sau từ 4 thành 6.",
  "positions": [
    [
      -40,
      10
    ],
    [
      90,
      24
    ],
    [
      8,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    48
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
    "guide": "Bấm Ong. Hai bông sinh hạt khi lúc nở cách nhau chưa tới hai nhịp.",
    "call": "Hạt mọc ở vườn kế bên",
    "alt": 4
  }
});
