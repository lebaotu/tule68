makeLesson("S068", {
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
        "Lời",
        0
      ],
      [
        "set",
        "Nhận",
        0
      ],
      [
        "go",
        -40,
        0
      ],
      [
        "say",
        "Chọn lời"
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
            "Nói"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Nói"
      ],
      [
        "set",
        "Lời",
        2
      ],
      [
        "set",
        "Nhận",
        0
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Lời"
          ],
          2
        ],
        [
          [
            "set",
            "Nhận",
            1
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Nhận"
          ],
          1
        ],
        [
          [
            "send",
            "Hòa"
          ]
        ],
        [
          [
            "say",
            "Thử lại"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Hòa"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        "Làm hòa"
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        50,
        10
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Lời",
    "Nhận"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Lời",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Lời": 2,
    "Nhận": 1,
    "say": "Làm hòa",
    "x": -40,
    "startX": -40,
    "other": 50,
    "otherY": 10
  },
  "hint": "Chọn lời đổ lỗi:Đổi mã lời từ 2 thành 1.",
  "positions": [
    [
      -40,
      0
    ],
    [
      50,
      10
    ],
    [
      0,
      -40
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
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Chọn lời xin lỗi. Bạn chỉ mỉm cười khi lời đó nhận trách nhiệm. Lời khác thì cả hai thử nói lại.",
    "call": "Hai bạn làm hòa hoặc thử nói lại",
    "alt": 4
  }
});
