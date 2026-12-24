makeLesson("S025", {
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
        "Hướng",
        80
      ],
      [
        "set",
        "Chạm",
        0
      ],
      [
        "set",
        "Chỗ",
        0
      ],
      [
        "set",
        "Bước",
        0
      ],
      [
        "go",
        -40,
        0
      ],
      [
        "say",
        "Chọn hướng"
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
            "Bật"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Bật"
      ],
      [
        "repeat",
        3,
        [
          [
            "dx",
            [
              "var",
              "Hướng"
            ]
          ],
          [
            "add",
            "Bước",
            1
          ],
          [
            "either",
            [
              ">",
              [
                "pos"
              ],
              100
            ],
            [
              [
                "set",
                "Hướng",
                [
                  "-",
                  0,
                  [
                    "var",
                    "Hướng"
                  ]
                ]
              ],
              [
                "dx",
                [
                  "var",
                  "Hướng"
                ]
              ],
              [
                "add",
                "Chạm",
                1
              ]
            ],
            [
              [
                "set",
                "Chỗ",
                [
                  "pos"
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "set",
        "Chỗ",
        [
          "pos"
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Chạm"
          ],
          0
        ],
        [
          [
            "send",
            "Đón"
          ],
          [
            "say",
            [
              "join",
              "Bật ",
              [
                "var",
                "Chạm"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Hụt"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Đón"
      ],
      [
        "go",
        [
          "var",
          "Chỗ"
        ],
        30
      ]
    ],
    [
      1,
      [
        "flag"
      ],
      [
        "go",
        -60,
        30
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        40,
        -40
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Hướng",
    "Chạm",
    "Chỗ",
    "Bước"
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
        "Hướng",
        20
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Hướng": -80,
    "Chạm": 1,
    "Chỗ": 100,
    "Bước": 3,
    "say": "Bật 1",
    "x": -40,
    "startX": -40,
    "other": 100,
    "otherY": 30
  },
  "hint": "Hướng quá ngắn:Đổi bước ngang từ 80 thành 20.",
  "positions": [
    [
      -40,
      0
    ],
    [
      -60,
      30
    ],
    [
      40,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    48,
    36
  ],
  "layers": [
    2,
    3,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Bóng đi theo hướng đã chọn. Chạm tường thì chỉ đổi chiều ngang, rồi bạn đồng hành đón đúng chỗ bóng dừng.",
    "call": "Bạn đón sau một lần bật",
    "alt": 4
  }
});
