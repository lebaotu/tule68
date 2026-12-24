makeLesson("S490", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Về"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Còn",
        1
      ],
      [
        "set",
        "Trước",
        0
      ],
      [
        "repeat",
        5,
        [
          [
            "set",
            "Ô",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Lối"
            ]
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Còn"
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
                    "Ô"
                  ],
                  1
                ],
                [
                  [
                    "add",
                    "Đi",
                    1
                  ],
                  [
                    "push",
                    [
                      "var",
                      "Trước"
                    ],
                    "Dãy"
                  ],
                  [
                    "set",
                    "Trước",
                    [
                      "var",
                      "i"
                    ]
                  ]
                ],
                [
                  [
                    "set",
                    "Còn",
                    0
                  ],
                  [
                    "add",
                    "Cô",
                    1
                  ]
                ]
              ]
            ],
            [
              [
                "add",
                "Cô",
                1
              ]
            ]
          ],
          [
            "add",
            "i",
            1
          ]
        ]
      ],
      [
        "go",
        [
          "-",
          [
            "×",
            [
              "var",
              "Đi"
            ],
            40
          ],
          80
        ],
        -20
      ],
      [
        "say",
        [
          "join",
          "Về ",
          [
            "var",
            "Đi"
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
        "Đi",
        0
      ],
      [
        "set",
        "Cô",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "wipe",
        "Lối"
      ],
      [
        "push",
        1,
        "Lối"
      ],
      [
        "push",
        1,
        "Lối"
      ],
      [
        "push",
        0,
        "Lối"
      ],
      [
        "push",
        1,
        "Lối"
      ],
      [
        "push",
        1,
        "Lối"
      ],
      [
        "go",
        -80,
        -20
      ],
      [
        "say",
        "Đặt chốt"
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
            "Về"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        140,
        -50
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "go",
        20,
        20
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Còn",
    "Đi",
    "Cô",
    "i",
    "Ô",
    "Trước"
  ],
  "lists": {
    "Dãy": [],
    "Lối": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Ô"
  ],
  "bugs": [
    {
      "path": [
        0,
        5,
        2,
        1,
        2,
        0,
        3,
        0
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Còn",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Còn": 0,
    "Đi": 2,
    "Cô": 3,
    "Trước": 2,
    "Khóa": 1,
    "list": "0,1",
    "say": "Về 2",
    "x": 0,
    "startX": -80
  },
  "hint": "Chốt không cắt:Đổi đặt hết đường thành còn đi.",
  "positions": [
    [
      -80,
      -20
    ],
    [
      40,
      40
    ],
    [
      140,
      -50
    ],
    [
      20,
      20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    40,
    70
  ],
  "layers": [
    4,
    3,
    1,
    2
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Xe nhỏ. Đi từ trường qua các ô còn mở. Ô chặn cắt đường, các ô phía sau thành vùng cô lập. Mỗi ô đi được nhớ ô ngay trước.",
    "call": "Vẽ đường về hoặc chỉ vùng bị cô lập",
    "alt": 4
  }
});
