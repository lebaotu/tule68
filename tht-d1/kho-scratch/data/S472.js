makeLesson("S472", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "A",
        8
      ],
      [
        "set",
        "B",
        3
      ],
      [
        "set",
        "Nặng",
        2
      ],
      [
        "go",
        -40,
        8
      ],
      [
        "say",
        "Chọn quả"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Cân"
      ]
    ],
    [
      0,
      [
        "receive",
        "Cân"
      ],
      [
        "set",
        "MớiA",
        [
          "-",
          [
            "var",
            "A"
          ],
          [
            "var",
            "Nặng"
          ]
        ]
      ],
      [
        "set",
        "MớiB",
        [
          "+",
          [
            "var",
            "B"
          ],
          [
            "var",
            "Nặng"
          ]
        ]
      ],
      [
        "set",
        "Cũ",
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
      ],
      [
        "set",
        "Mới",
        [
          "math",
          "abs",
          [
            "-",
            [
              "var",
              "MớiA"
            ],
            [
              "var",
              "MớiB"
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
            "Mới"
          ],
          [
            "var",
            "Cũ"
          ]
        ],
        [
          [
            "send",
            "Nhẹ"
          ],
          [
            "say",
            [
              "join",
              "Lệch ",
              [
                "var",
                "Mới"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Nặng thêm"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Nhẹ"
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
    "A",
    "B",
    "Nặng",
    "MớiA",
    "MớiB",
    "Cũ",
    "Mới"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        4
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Nặng",
        6
      ]
    }
  ],
  "count": 1,
  "tests": {
    "A": 8,
    "B": 3,
    "Nặng": 2,
    "MớiA": 6,
    "MớiB": 5,
    "Cũ": 5,
    "Mới": 1,
    "say": "Lệch 1",
    "x": -40,
    "startX": -40
  },
  "hint": "Chuyển quả nặng hơn:Đổi quả chuyển từ 2 thành 6.",
  "positions": [
    [
      -40,
      8
    ],
    [
      86,
      20
    ],
    [
      6,
      -30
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
    "guide": "Bấm Giỏ sao. Chuyển quả nặng 2 từ giỏ 8 sang giỏ 3. Độ lệch mới phải nhỏ hơn độ lệch cũ.",
    "call": "Chỉ quả nên chuyển cùng độ lệch mới",
    "alt": 4
  }
});
