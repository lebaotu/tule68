makeLesson("S234", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Tô"
      ],
      [
        "set",
        "i",
        0
      ],
      [
        "set",
        "Đỏ",
        0
      ],
      [
        "set",
        "Xanh",
        0
      ],
      [
        "repeat",
        7,
        [
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              "=",
              [
                "mod",
                [
                  "var",
                  "i"
                ],
                2
              ],
              1
            ],
            [
              [
                "either",
                [
                  "=",
                  [
                    "var",
                    "Màu"
                  ],
                  1
                ],
                [
                  [
                    "add",
                    "Đỏ",
                    1
                  ],
                  [
                    "push",
                    1,
                    "Dãy"
                  ]
                ],
                [
                  [
                    "add",
                    "Xanh",
                    1
                  ],
                  [
                    "push",
                    2,
                    "Dãy"
                  ]
                ]
              ]
            ],
            [
              [
                "either",
                [
                  "=",
                  [
                    "var",
                    "Màu"
                  ],
                  1
                ],
                [
                  [
                    "add",
                    "Xanh",
                    1
                  ],
                  [
                    "push",
                    2,
                    "Dãy"
                  ]
                ],
                [
                  [
                    "add",
                    "Đỏ",
                    1
                  ],
                  [
                    "push",
                    1,
                    "Dãy"
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "send",
        "Đếm"
      ],
      [
        "say",
        [
          "join",
          "Đỏ ",
          [
            "var",
            "Đỏ"
          ]
        ]
      ]
    ],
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
        "Màu",
        1
      ],
      [
        "set",
        "Đỏ",
        0
      ],
      [
        "set",
        "Xanh",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "go",
        -20,
        10
      ],
      [
        "say",
        "Chọn màu"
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
            "Tô"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Đếm"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Đếm"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "Xanh"
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Đếm"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Màu",
    "i",
    "Đỏ",
    "Xanh",
    "Giờ"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i"
  ],
  "bugs": [
    {
      "path": [
        1,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Màu",
        2
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Màu": 1,
    "Đỏ": 4,
    "Xanh": 3,
    "Giờ": 3,
    "list": "1,2,1,2,1,2,1",
    "say": "Đỏ 4",
    "x": -20,
    "startX": -20
  },
  "hint": "Đổi màu đầu:Đổi màu đầu từ 1 thành 2.",
  "positions": [
    [
      -20,
      10
    ],
    [
      90,
      30
    ],
    [
      -140,
      70
    ],
    [
      10,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    50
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
    "guide": "Bấm Thẻ số. Màu đầu 1 tô số lẻ. Số chẵn lấy màu còn lại. Đếm từng màu trong bảy vị trí.",
    "call": "Đếm từng màu trong đoạn chỉ định",
    "alt": 4
  },
  "dense": true
});
