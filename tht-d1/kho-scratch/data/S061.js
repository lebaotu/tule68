makeLesson("S061", {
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
        "say",
        "Chờ giọt"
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
            "wear",
            "Hai"
          ],
          [
            "send",
            "Nở"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Nở"
      ],
      [
        "say",
        "Hoa hé"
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
      3,
      [
        "receive",
        "Nở"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        1,
        2,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        "wear",
        "Một"
      ]
    }
  ],
  "count": 1,
  "tests": {
    "wear": 2,
    "Khóa": 1,
    "say": "Hoa hé"
  },
  "hint": "Giữ dáng cũ:Đổi dáng Mầm từ Hai về Một.",
  "positions": [
    [
      -20,
      -30
    ],
    [
      110,
      50
    ],
    [
      -110,
      70
    ],
    [
      60,
      -20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    80,
    80
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm giọt trên Mầm. Mầm đổi dáng sau khi nước ngấm, Ong đọc lời và Hoa hé.",
    "call": "Hoa hé dưới nắng",
    "alt": 4
  }
});
