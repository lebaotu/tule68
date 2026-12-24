makeLesson("S184", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Nối"
      ],
      [
        "set",
        "Chéo",
        0
      ],
      [
        "set",
        "Thẳng",
        0
      ],
      [
        "up"
      ],
      [
        "go",
        0,
        0
      ],
      [
        "down"
      ],
      [
        "repeat",
        2,
        [
          [
            "set",
            "CònX",
            [
              "-",
              [
                "var",
                "Bx"
              ],
              [
                "pos"
              ]
            ]
          ],
          [
            "set",
            "CònY",
            [
              "-",
              [
                "var",
                "By"
              ],
              [
                "height"
              ]
            ]
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "CònX"
              ],
              0
            ],
            [
              [
                "dy",
                40
              ],
              [
                "add",
                "Thẳng",
                1
              ]
            ],
            [
              [
                "either",
                [
                  "=",
                  [
                    "var",
                    "CònY"
                  ],
                  0
                ],
                [
                  [
                    "dx",
                    40
                  ],
                  [
                    "add",
                    "Thẳng",
                    1
                  ]
                ],
                [
                  [
                    "go",
                    [
                      "+",
                      [
                        "pos"
                      ],
                      40
                    ],
                    [
                      "+",
                      [
                        "height"
                      ],
                      40
                    ]
                  ],
                  [
                    "add",
                    "Chéo",
                    1
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "up"
      ],
      [
        "push",
        [
          "var",
          "Chéo"
        ],
        "Dãy"
      ],
      [
        "send",
        "Đếm"
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Chéo"
          ],
          0
        ],
        [
          [
            "say",
            [
              "join",
              "Chéo ",
              [
                "var",
                "Chéo"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Chưa chéo"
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
        "Bx",
        80
      ],
      [
        "set",
        "By",
        40
      ],
      [
        "set",
        "Chéo",
        0
      ],
      [
        "set",
        "Thẳng",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "clear"
      ],
      [
        "up"
      ],
      [
        "dir",
        90
      ],
      [
        "go",
        0,
        0
      ],
      [
        "say",
        "Chọn hai ô"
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
            "Nối"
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
        "Biển",
        [
          "var",
          "Chéo"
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
        "set",
        "Giờ",
        [
          "var",
          "Thẳng"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Bx",
    "By",
    "CònX",
    "CònY",
    "Chéo",
    "Thẳng",
    "Biển",
    "Giờ"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "CònX",
    "CònY"
  ],
  "bugs": [
    {
      "path": [
        1,
        4
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "By",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Bx": 80,
    "By": 40,
    "Chéo": 1,
    "Thẳng": 1,
    "Biển": 1,
    "Giờ": 1,
    "list": "1",
    "lines": 2,
    "say": "Chéo 1",
    "x": 80,
    "y": 40,
    "startX": 0
  },
  "hint": "Hạ ô đích:Đổi tâm dọc của ô đích từ 40 thành 0.",
  "positions": [
    [
      0,
      0
    ],
    [
      140,
      -40
    ],
    [
      -150,
      80
    ],
    [
      150,
      80
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    36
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
    "guide": "Bấm Bút vẽ. Nối ô (0, 0) với ô (2, 1). Khi còn lệch cả hai phía thì kẻ một đoạn chéo 40. Hết một phía thì đi thẳng. Đếm số đoạn chéo.",
    "call": "Đếm số đoạn chéo đã kẻ",
    "alt": 4
  },
  "dense": true,
  "pen": true
});
