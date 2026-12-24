makeLesson("S225", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Mở"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Đối",
        0
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "set",
            "Trang",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "if",
            [
              "=",
              [
                "var",
                "Trang"
              ],
              [
                "var",
                "Chọn"
              ]
            ],
            [
              [
                "either",
                [
                  "=",
                  [
                    "mod",
                    [
                      "var",
                      "Trang"
                    ],
                    2
                  ],
                  0
                ],
                [
                  [
                    "set",
                    "Đối",
                    [
                      "+",
                      [
                        "var",
                        "Trang"
                      ],
                      1
                    ]
                  ]
                ],
                [
                  [
                    "set",
                    "Đối",
                    [
                      "-",
                      [
                        "var",
                        "Trang"
                      ],
                      1
                    ]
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
            "Đối"
          ],
          0
        ],
        [
          [
            "send",
            "Kề"
          ],
          [
            "say",
            [
              "join",
              "Mở ",
              [
                "var",
                "Đối"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Thiếu trang"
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
        "Chọn",
        7
      ],
      [
        "set",
        "Đối",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        5,
        "Dãy"
      ],
      [
        "push",
        6,
        "Dãy"
      ],
      [
        "push",
        7,
        "Dãy"
      ],
      [
        "push",
        8,
        "Dãy"
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Chọn trang"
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
            "Mở"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Kề"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Chọn",
    "Trang",
    "Đối",
    "i"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Trang"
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
        "Chọn",
        4
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Chọn": 7,
    "Đối": 6,
    "list": "5,6,7,8",
    "say": "Mở 6",
    "x": -40,
    "startX": -40
  },
  "hint": "Chọn trang ngoài sách:Đổi trang chọn từ 7 thành 4.",
  "positions": [
    [
      -40,
      10
    ],
    [
      80,
      20
    ],
    [
      10,
      -36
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
    "guide": "Bấm Cú. Trang chẵn ở bên trái thì trang đối diện là trang kế. Trang lẻ ở bên phải thì trang đối diện là trang liền trước.",
    "call": "Mở đúng cặp trang kề nhau",
    "alt": 4
  }
});
