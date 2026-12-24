makeLesson("S412", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Dài",
        10
      ],
      [
        "say",
        "Đặt gang"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Đo"
      ]
    ],
    [
      0,
      [
        "receive",
        "Đo"
      ],
      [
        "set",
        "Trọn",
        0
      ],
      [
        "set",
        "Còn",
        [
          "var",
          "Dài"
        ]
      ],
      [
        "repeat",
        3,
        [
          [
            "add",
            "Trọn",
            1
          ],
          [
            "add",
            "Còn",
            -3
          ]
        ]
      ],
      [
        "set",
        "Dư",
        [
          "var",
          "Còn"
        ]
      ],
      [
        "say",
        [
          "join",
          "Gang ",
          [
            "var",
            "Trọn"
          ]
        ]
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
    "Dài",
    "Còn",
    "Trọn",
    "Dư"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        2,
        4
      ],
      "kind": "variable",
      "wrong": [
        "repeat",
        2,
        [
          [
            "add",
            "Trọn",
            1
          ],
          [
            "add",
            "Còn",
            -3
          ]
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Dài": 10,
    "Còn": 1,
    "Trọn": 3,
    "Dư": 1,
    "say": "Gang 3",
    "x": -30,
    "startX": -30
  },
  "hint": "Bớt một gang:Đổi số gang lặp từ 3 thành 2.",
  "positions": [
    [
      -30,
      0
    ],
    [
      80,
      20
    ],
    [
      0,
      -20
    ],
    [
      0,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    50,
    70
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
    "guide": "Bấm Bạn nhỏ. Gang tay dài 3, đặt liền nhau trên cạnh bàn dài 10. Phần dư ngắn hơn một gang.",
    "call": "Ghi số gang trọn và phần ngắn hơn",
    "alt": 4
  }
});
