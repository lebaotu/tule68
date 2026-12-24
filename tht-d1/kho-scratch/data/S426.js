makeLesson("S426", {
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
        "Trái",
        5
      ],
      [
        "set",
        "Phải",
        3
      ],
      [
        "go",
        -36,
        8
      ],
      [
        "say",
        "Chia quả"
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
            "Ghép"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Ghép"
      ],
      [
        "set",
        "Đôi",
        0
      ],
      [
        "set",
        "A",
        [
          "var",
          "Trái"
        ]
      ],
      [
        "set",
        "B",
        [
          "var",
          "Phải"
        ]
      ],
      [
        "repeat",
        5,
        [
          [
            "if",
            [
              ">",
              [
                "var",
                "A"
              ],
              0
            ],
            [
              [
                "if",
                [
                  ">",
                  [
                    "var",
                    "B"
                  ],
                  0
                ],
                [
                  [
                    "add",
                    "Đôi",
                    1
                  ],
                  [
                    "add",
                    "A",
                    -1
                  ],
                  [
                    "add",
                    "B",
                    -1
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "A"
          ],
          0
        ],
        [
          [
            "say",
            [
              "join",
              "Trái ",
              [
                "var",
                "A"
              ]
            ]
          ],
          [
            "send",
            "Lẻ"
          ]
        ],
        [
          [
            "either",
            [
              ">",
              [
                "var",
                "B"
              ],
              0
            ],
            [
              [
                "say",
                [
                  "join",
                  "Phải ",
                  [
                    "var",
                    "B"
                  ]
                ]
              ]
            ],
            [
              [
                "say",
                "Đều"
              ]
            ]
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Lẻ"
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
    "Trái",
    "Phải",
    "A",
    "B",
    "Đôi"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Trái",
        3
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Trái": 5,
    "Phải": 3,
    "A": 2,
    "B": 0,
    "Đôi": 3,
    "say": "Trái 2",
    "x": -36,
    "startX": -36
  },
  "hint": "San đều hai bên:Đổi bên trái từ 5 thành 3.",
  "positions": [
    [
      -36,
      8
    ],
    [
      88,
      20
    ],
    [
      8,
      -28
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
    "guide": "Bấm Bạn nhỏ. Ghép từng đôi quả đối diện. Bên còn quả lẻ là bên nhiều hơn.",
    "call": "Chỉ bên nhiều hơn bằng phần không có đôi",
    "alt": 4
  }
});
